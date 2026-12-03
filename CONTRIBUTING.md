# Contributing

This repository now has two connected halves:

- **Built with Devin** — the verified registry of products, Bots, enterprise deployments, tools, and field reports.
- **Build with Devin** — the four-language curriculum in [`CURRICULUM.md`](CURRICULUM.md) and [`guides/`](guides/).

Contributions are welcome in either half. Keep claims real, sourced, and honestly scoped.

## Add a registry entry

Open a PR that adds your entry to the right section, in this format:

```markdown
- **[Name](https://example.com)** — One sentence: what it is and how Devin was involved.
```

Or open an issue titled `Add: <name>` with the same info and I'll list it.

### What qualifies

- **Products built with Devin** — software where Devin authored a substantial share of the code. Links can point at a repo, a demo, a post, or a session transcript.
- **Bots & integrations** — anything that puts Devin inside another product or surface.
- **Tooling around Devin** — tools that extend Devin itself.
- **Community media** — news, tutorials, directories about Devin.

### Registry quality bar

This is a curated list, not a directory. An entry must be **real and verifiable**:

- **Working substance** — actual code, not a scaffold, empty README, or "coming soon". If it can't be run or read today, it doesn't get listed.
- **Honest scope** — the description must say what it actually does, not what it aspires to.
- **Clean standing** — nothing that exists to circumvent Cognition's terms (for example, repackaging free-plan access as an API product). Tools that extend Devin legitimately are welcome.
- **Sources** — claims, numbers, and outcomes must come from the project itself or a linked write-up. No vibes.

Maintained is preferred; complete-and-quiet is fine; abandoned stubs get pruned.

## Improve a curriculum guide

Curriculum guides teach a **documented, reproducible** Devin usage:

- a pattern distilled from a named, published deployment;
- an official product surface explained with working detail;
- a correction when the product or a source changes.

Do not add hypothetical "how you could use Devin" material, marketing content, or overlapping guides. Prefer improving the existing guide. The maintainer quality contract is in [`ops/curriculum/quality-bar.md`](ops/curriculum/quality-bar.md).

Guide edits must be mirrored in `guides/`, `guides/zh/`, `guides/ja/`, and `guides/pt/` in the same PR. Write Chinese, Japanese, and Portuguese for their readers — not literal translationese.

## Rules

- One line per registry entry, link first. No marketing copy.
- Mark unofficial projects clearly — nothing should imply Cognition endorsement.
- Every claim needs a source; every source needs a live link.
- Numbers come from the cited deployment, not estimates.
- Dead links and abandoned entries get pruned periodically.
- One coherent change per PR.

## Required maintenance pipeline

After editing `README.md`, `CURRICULUM*.md`, or anything under `guides/`, run:

```bash
python3 -m pip install -r tools/requirements.txt
python3 tools/sync.py
python3 tools/audit_curriculum.py
python3 tools/audit_site_sources.py
python3 tools/build_guides.py
python3 tools/export_registry.py
python3 tools/export_agent_surface.py
python3 tools/check_links.py
python3 -m unittest discover -s tools
```

`python3 tools/sync.py --write` may be used to rewrite stale stats lines; rerun it without `--write` afterward. CI fails on drift.

## Maintainer automation

The lean Devin Bot fleet that maintains this unified registry and curriculum is defined in [`ops/bot-fleet/`](ops/bot-fleet/). The fleet uses pull requests; it does not publish directly to `main`.
