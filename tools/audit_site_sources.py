#!/usr/bin/env python3
"""Guard public-site official references against unofficial or stale source drift."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INVENTORY = ROOT / "ops/site-upgrade/official-page-inventory.json"
VERIFIED = ROOT / "ops/site-upgrade/verified-official-urls.json"
OFFICIAL = re.compile(r"^https://(?:docs\.devin\.ai|devin\.ai|learndevin\.com|cognition\.com|github\.com/CognitionAI)(?:[/?#]|$)")
URL_RE = re.compile(r"https?://[^)\s>\]\"']+")


def norm(url):
    url = url.rstrip(".,;:!?)\"'").split("#")[0].split("?")[0].rstrip("/")
    for suffix in ("/index.md", ".md"):
        if url.endswith(suffix):
            url = url[: -len(suffix)]
    return url


def inventory_urls():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    urls = set()
    for pages in data.values():
        for page in pages:
            urls.add(norm(page["url"]))
    urls.update(norm(u) for u in json.loads(VERIFIED.read_text(encoding="utf-8"))["urls"])
    return urls


def public_files():
    files = [ROOT / "README.md", ROOT / "docs/index.html", ROOT / "docs/economics.md", ROOT / "docs/devin-bots-anatomy.md", ROOT / "docs/reproducing-devin-bots.md"]
    files.extend(sorted((ROOT / "guides").glob("*.md")))
    return [p for p in files if p.exists()]


def main():
    known = inventory_urls()
    errors = []
    checked = 0
    for path in public_files():
        text = path.read_text(encoding="utf-8")
        for raw in URL_RE.findall(text):
            url = norm(raw)
            if not OFFICIAL.match(url):
                continue
            if url.startswith("https://github.com/CognitionAI/"):
                checked += 1
                continue
            checked += 1
            if url not in known:
                errors.append(f"{path.relative_to(ROOT)}: official URL missing from inventory/verified list: {raw}")
    if errors:
        print("official source audit failed:")
        print("\n".join(errors))
        return 1
    print(f"official source audit passed: {checked} first-party references across {len(public_files())} public files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
