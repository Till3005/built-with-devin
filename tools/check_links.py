#!/usr/bin/env python3
"""Check local Markdown links and generated guide HTML links."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://till3005.github.io/built-with-devin/"
PLACEHOLDER = re.compile(r"\{[A-Za-z_]\w*\}")
MD_TARGET = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))")


def markdown_errors(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            token, rest = marker.groups()
            if fence is None:
                fence = token
                continue
            if token.startswith(fence) and not rest.strip():
                fence = None
                continue
        if fence:
            continue
        for angle, bare in MD_TARGET.findall(line):
            target = angle or bare
            if PLACEHOLDER.search(unquote(target)):
                yield number, f"unresolved placeholder: {target}"
                continue
            parts = urlsplit(target)
            if not (parts.scheme or parts.netloc) and parts.path:
                local = unquote(parts.path)
                candidate = ROOT / local.lstrip("/") if local.startswith("/") else path.parent / local
                if not candidate.exists():
                    yield number, f"missing local target: {target}"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        self.targets.extend(
            (self.getpos()[0], value) for name, value in attrs
            if name in {"href", "src", "poster"} and value
        )


def html_errors(page):
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    for line, target in parser.targets:
        if PLACEHOLDER.search(unquote(target)):
            yield line, f"unresolved placeholder: {target}"
            continue
        if target.startswith("#"):
            continue
        absolute = urljoin(SITE + page.relative_to(DOCS).as_posix(), target)
        parts = urlsplit(absolute)
        if parts.hostname == "docs.devin.ai" and parts.path.endswith(".html"):
            yield line, f"unexpected .html suffix on official docs URL: {target}"
        if absolute.startswith(SITE):
            local = DOCS / unquote(parts.path.removeprefix("/built-with-devin/"))
            if local.is_dir():
                local /= "index.html"
            if not local.is_file():
                yield line, f"missing Pages target: {target}"


def sitemap_errors(pages):
    sitemap = (DOCS / "sitemap.xml").read_text(encoding="utf-8")
    for page in pages:
        if page.name == "index.html":
            continue
        url = SITE + page.relative_to(DOCS).as_posix()
        if url not in sitemap:
            yield f"missing sitemap URL: {url}"


def main():
    failures = 0

    markdown_pages = sorted((ROOT / "guides").rglob("*.md"))
    markdown_pages += [ROOT / "CURRICULUM.md"] + sorted(ROOT.glob("CURRICULUM.*.md"))
    for path in markdown_pages:
        for line, error in markdown_errors(path):
            failures += 1
            print(f"{path.relative_to(ROOT)}:{line}: {error}")
    print(f"Checked {len(markdown_pages)} Markdown pages")

    html_pages = sorted((DOCS / "guides").rglob("*.html"))
    html_failures = 0
    for page in html_pages:
        for line, error in html_errors(page):
            html_failures += 1
            print(f"{page.relative_to(DOCS)}:{line}: {error}")
    for error in sitemap_errors(html_pages):
        html_failures += 1
        print(error)
    print(f"Checked {len(html_pages)} guide HTML pages: {html_failures} link errors")
    failures += html_failures
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
