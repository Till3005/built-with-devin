#!/usr/bin/env python3
"""Audit Build with Devin curriculum integrity inside built-with-devin.

Hard failures are integrity problems that make the curriculum unreliable:
missing translations, broken curriculum index guide links, duplicate guide numbers,
missing core sections, or a coverage matrix that references files that do
not exist. Coverage gaps are reported but do not fail the build.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("zh", "ja", "pt")
COVERAGE = ROOT / "ops" / "curriculum" / "coverage.json"
SOURCE_DATES = ROOT / "ops" / "curriculum" / "source-dates.json"
VALID_STATUSES = {"covered", "partial", "gap", "watch"}
GUIDE_LINK = re.compile(r"guides/[a-z0-9/-]+\.mdx?\b")
OFFICIAL_SOURCE = re.compile(r"^https://(?:docs\.devin\.ai|devin\.ai|learndevin\.com|cognition\.com|github\.com/CognitionAI)(?:[/?#]|$)")

REQUIRED_MARKERS = {
    "goal": "**Goal:**",
    "level": "**Level:**",
    "source_header": "**Source",
}

REQUIRED_HEADINGS = {
    "verification": re.compile(r"^##\s+Verify\b", re.MULTILINE),
    "pitfalls": re.compile(r"^##\s+Pitfalls\b", re.MULTILINE),
    "knowledge_check": re.compile(r"^##\s+Knowledge check\b", re.MULTILINE),
    "sources_section": re.compile(r"^##\s+Sources\b", re.MULTILINE),
}


def guide_links(md_text):
    return sorted(set(GUIDE_LINK.findall(md_text)))


def has_official_source(text):
    return any(OFFICIAL_SOURCE.match(url) for url in re.findall(r"https?://[^)\s>]+", text))


def english_guide_number(text):
    first = text.splitlines()[0] if text.splitlines() else ""
    match = re.match(r"# Guide (\d+)\b", first)
    return int(match.group(1)) if match else None


def title_number(text):
    first = text.splitlines()[0] if text.splitlines() else ""
    match = re.match(r"#\s*(?:Guide|指南|ガイド|Guia)\s+(\d+)\b", first, re.IGNORECASE)
    return int(match.group(1)) if match else None


def structural_lines(text):
    fence_char = None
    fence_length = 0
    for line in text.splitlines():
        match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_length = len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_length:
                fence_char = None
                fence_length = 0
                continue
        if fence_char is None:
            yield line


def structural_text(text):
    return "\n".join(structural_lines(text))


def h2_count(text):
    return sum(1 for line in structural_lines(text) if line.startswith("## "))


def audit_guide_link(link, readme_name, errors):
    if not link.endswith(".md"):
        errors.append(f"{readme_name} uses unsupported guide link extension: {link}")
        return
    if not (ROOT / link).exists():
        errors.append(f"{readme_name} links missing file: {link}")


def audit_guides():
    errors = []
    warnings = []
    guides = sorted((ROOT / "guides").glob("*.md"))
    numbers = {}

    for path in guides:
        text = path.read_text()
        rel = path.relative_to(ROOT)
        for name, marker in REQUIRED_MARKERS.items():
            if marker not in text:
                errors.append(f"{rel}: missing {name} marker {marker!r}")
        if not has_official_source(text):
            errors.append(f"{rel}: missing official product documentation source")
        structural = structural_text(text)
        for name, pattern in REQUIRED_HEADINGS.items():
            if not pattern.search(structural):
                errors.append(f"{rel}: missing {name} section")

        number = english_guide_number(text)
        if number is not None:
            numbers.setdefault(number, []).append(str(rel))

        for lang in LANGS:
            translated = ROOT / "guides" / lang / path.name
            if not translated.exists():
                errors.append(f"missing translation: {translated.relative_to(ROOT)}")
                continue
            translated_text = translated.read_text()
            translated_number = title_number(translated_text)
            if translated_number != number:
                errors.append(
                    f"{translated.relative_to(ROOT)}: title number {translated_number} "
                    f"does not match English guide number {number}"
                )
            if h2_count(translated_text) != h2_count(text):
                errors.append(
                    f"{translated.relative_to(ROOT)}: section count does not match {rel}"
                )
            if not has_official_source(translated_text):
                errors.append(f"{translated.relative_to(ROOT)}: missing official product documentation source")

    for number, paths in sorted(numbers.items()):
        if len(paths) > 1:
            errors.append(f"duplicate guide number {number}: {', '.join(paths)}")

    readme = (ROOT / "CURRICULUM.md").read_text()
    for link in guide_links(readme):
        if link.startswith("guides/"):
            audit_guide_link(link, "CURRICULUM.md", errors)

    for lang in LANGS:
        lang_readme = ROOT / f"CURRICULUM.{lang}.md"
        if not lang_readme.exists():
            errors.append(f"missing CURRICULUM.{lang}.md")
            continue
        for link in guide_links(lang_readme.read_text()):
            if link.startswith(f"guides/{lang}/"):
                audit_guide_link(link, f"CURRICULUM.{lang}.md", errors)

    return errors, warnings, len(guides)


def audit_source_dates():
    if not SOURCE_DATES.exists():
        return [f"missing source-date registry: {SOURCE_DATES.relative_to(ROOT)}"]
    try:
        dates = json.loads(SOURCE_DATES.read_text()).get("dates", {})
    except json.JSONDecodeError as exc:
        return [f"source-date registry is invalid JSON: {exc}"]

    errors = []
    actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "guides").rglob("*.md")}
    recorded = set(dates)
    for rel in sorted(actual - recorded):
        errors.append(f"source-date registry missing {rel}")
    for rel in sorted(recorded - actual):
        errors.append(f"source-date registry has stale entry {rel}")
    for rel in sorted(actual & recorded):
        value = str(dates.get(rel, ""))
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError("not YYYY-MM-DD")
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            errors.append(f"source-date registry {rel}: invalid date {dates.get(rel)!r}")
    return errors


def audit_coverage():
    errors = []
    rows = []
    if not COVERAGE.exists():
        return [f"missing coverage matrix: {COVERAGE.relative_to(ROOT)}"], rows

    try:
        data = json.loads(COVERAGE.read_text())
    except json.JSONDecodeError as exc:
        return [f"coverage matrix is invalid JSON: {exc}"], rows

    rows = data.get("areas")
    if not isinstance(rows, list):
        return ["coverage matrix must contain an 'areas' list"], []

    seen = set()
    for index, row in enumerate(rows, start=1):
        label = row.get("id", f"row {index}")
        if label in seen:
            errors.append(f"coverage matrix duplicate id: {label}")
        seen.add(label)

        for field in ("id", "area", "status", "priority"):
            if field not in row:
                errors.append(f"coverage matrix {label}: missing {field}")
        if row.get("status") not in VALID_STATUSES:
            errors.append(f"coverage matrix {label}: invalid status {row.get('status')!r}")
        if row.get("priority") not in {"P0", "P1", "P2"}:
            errors.append(f"coverage matrix {label}: invalid priority {row.get('priority')!r}")
        official_sources = row.get("official_sources", [])
        if not official_sources and not row.get("evidence_only"):
            errors.append(f"coverage matrix {label}: missing official_sources")
        for url in official_sources:
            if not OFFICIAL_SOURCE.match(url):
                errors.append(f"coverage matrix {label}: non-official URL in official_sources: {url}")

        guides = row.get("guides", [])
        if not isinstance(guides, list):
            errors.append(f"coverage matrix {label}: guides must be a list")
            guides = []
        if row.get("status") == "covered" and not guides:
            errors.append(f"coverage matrix {label}: covered outcome has no guide reference")
        for guide in guides:
            if not guide.startswith("guides/") or not guide.endswith(".md"):
                errors.append(f"coverage matrix {label}: invalid guide reference {guide}")
            elif not (ROOT / guide).exists():
                errors.append(f"coverage matrix {label}: missing guide file {guide}")

    return errors, rows


def main():
    errors, warnings, guide_count = audit_guides()
    coverage_errors, rows = audit_coverage()
    errors.extend(coverage_errors)
    errors.extend(audit_source_dates())

    counts = {status: 0 for status in sorted(VALID_STATUSES)}
    for row in rows:
        counts[row.get("status")] = counts.get(row.get("status"), 0) + 1

    print(f"guides audited: {guide_count}")
    if rows:
        print("coverage: " + ", ".join(f"{k}={counts[k]}" for k in sorted(counts)))
        gaps = [row["id"] for row in rows if row.get("status") in {"gap", "partial"}]
        print("open coverage gaps/partials: " + (", ".join(gaps) if gaps else "none"))

    for warning in warnings:
        print("WARN: " + warning)
    if errors:
        for error in errors:
            print("ERROR: " + error)
        return 1
    print("curriculum audit passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
