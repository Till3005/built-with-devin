#!/usr/bin/env python3
"""Export agent-facing navigation surfaces: docs/llms.txt and docs/curriculum.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://till3005.github.io/built-with-devin"
REPO = "https://github.com/Till3005/built-with-devin"
LANGS = ["en", "zh", "ja", "pt"]

ROW = re.compile(r"^\|\s*(\d+|ref|—)\s*\|\s*\[([^\]]+)\]\(guides/([^)]+\.md)\)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|")
LINKS = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")


def plain(md):
    return LINKS.sub(r"\1", re.sub(r"[*_`]", "", md)).strip()


def source_links(md):
    return [{"text": text.strip(), "url": url.strip()} for text, url in LINKS.findall(md)]


def curriculum_guides():
    text = (ROOT / "CURRICULUM.md").read_text(encoding="utf-8")
    stage = None
    guides = []
    for line in text.splitlines():
        stage_match = re.match(r"^### (Stage \d+ · .+)", line)
        if stage_match:
            stage = stage_match.group(1)
            continue
        row = ROW.match(line)
        if not row or stage is None:
            continue
        number, title, source, outcome, based_on, level = row.groups()
        slug = Path(source).stem
        html_prefix = "guides" if slug == "index" else f"guides/{slug}"
        guides.append({
            "id": int(number) if number.isdigit() else number,
            "slug": slug,
            "title": plain(title),
            "stage": stage,
            "level": plain(level),
            "outcome": plain(outcome),
            "based_on": source_links(based_on),
            "sources": {
                "markdown": f"{REPO}/blob/main/guides/{slug}.md",
                "translations": {lang: f"{REPO}/blob/main/guides/{lang}/{slug}.md" for lang in LANGS[1:]},
            },
            "urls": {lang: f"{SITE}/{html_prefix}.html" if lang == "en" else f"{SITE}/guides/{lang}/{slug}.html" for lang in LANGS},
        })
    return guides


def write_curriculum_json(guides):
    payload = {
        "schema_version": 1,
        "name": "Build with Devin curriculum",
        "canonical": f"{SITE}/guides/",
        "repository": REPO,
        "license": "CC0-1.0",
        "languages": LANGS,
        "guide_count": len(guides),
        "guides": guides,
    }
    (DOCS / "curriculum.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_llms(guides):
    lines = [
        "# Built with Devin",
        "",
        "> Unofficial, source-backed registry and curriculum for real work built with Devin. Prefer the machine-readable endpoints below before crawling HTML.",
        "",
        "## Machine-readable data",
        "",
        f"- [Registry JSON]({SITE}/registry.json): verified deployments, products, enterprise cases, templates, and source links",
        f"- [Curriculum JSON]({SITE}/curriculum.json): ordered guide catalog with outcomes, levels, source links, and four-language URLs",
        f"- [RSS feed]({SITE}/feed.xml): newly indexed registry entries",
        f"- [Sitemap]({SITE}/sitemap.xml): canonical public pages",
        "",
        "## Canonical sources",
        "",
        f"- [Registry source]({REPO}/blob/main/README.md): human-readable source of truth for registry entries",
        f"- [Curriculum source]({REPO}/blob/main/CURRICULUM.md): curriculum structure and learning-path source of truth",
        f"- [Contribution rules]({REPO}/blob/main/CONTRIBUTING.md): evidence and maintenance requirements",
        "",
        "## Guides",
        "",
    ]
    for guide in guides:
        lines.append(f"- [{guide['id']} · {guide['title']}]({guide['urls']['en']}): {guide['outcome']} ({guide['stage']}; {guide['level']})")
    lines.extend(["", "## Notes", "", "- Community project; not affiliated with Cognition AI.", "- Every quantitative claim should be checked against the linked source before reuse.", ""])
    (DOCS / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def main():
    guides = curriculum_guides()
    write_curriculum_json(guides)
    write_llms(guides)
    print(f"exported {len(guides)} guides to docs/curriculum.json and docs/llms.txt")


if __name__ == "__main__":
    main()
