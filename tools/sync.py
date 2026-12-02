#!/usr/bin/env python3
"""Single-source-of-truth sync for built-with-devin.

README.md (English) is the registry source of truth; CURRICULUM.md is the
curriculum source of truth. This script:
  1. Counts real registry entries per section in README.md.
  2. Rewrites the stats line in every README.<lang>.md and docs/index.html.
  3. Counts curriculum guides and rewrites the stats line in CURRICULUM.<lang>.md.
  4. Checks registry external-link parity and curriculum guide-link parity.
  Exits 1 on any drift; --write to fix stats in place.

Usage: python3 tools/sync.py [--write]
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ['zh', 'ja', 'pt']

def section(lines, start_pat, end_pat=r'^#{2,3} '):
    i = next(i for i, l in enumerate(lines) if re.match(start_pat, l))
    j = next((i + 1 + k for k, l in enumerate(lines[i + 1:]) if re.match(end_pat, l)), len(lines))
    return lines[i:j]

def table_rows(lines):
    return [l for l in lines if l.startswith('| ') and not l.startswith('| ---')
            and not re.match(r'\|\s*\w+\s*\|\s*\w+', l.split('---')[0] or '') and 'Owner' not in l and 'Company' not in l and 'Template' not in l]

def bullets(lines):
    return [l for l in lines if l.startswith('- ')]

def counts(md):
    lines = md.splitlines()
    dep = table_rows(section(lines, r'^### Documented deployments'))
    prod = bullets(section(lines, r'^## Products built'))
    side = next((i for i, l in enumerate(prod) if 'Side quest' in l or 'side quest' in l), None)
    if side is not None:
        prod = prod[:side]
    ent = table_rows(section(lines, r'^## Enterprise deployments'))
    tools = len(bullets(section(lines, r'^## Bots & surfaces'))) \
          + len(bullets(section(lines, r'^## SDKs'))) \
          + len(bullets(section(lines, r'^## Tooling around Devin')))
    reports = len(bullets(section(lines, r'^## Patterns & write-ups')))
    return {'bots': len(dep), 'enterprise': len(ent), 'products': len(prod),
            'tools': tools, 'reports': reports}


CURRICULUM_STATS = {
    'en': ('guides ·',
           "**{g}** guides · **{s}** stages · every pattern reverse-engineered from a named, documented deployment"),
    'zh': ('篇指南',
           "**{g}** 篇指南 · **{s}** 个阶段 · 每个模式都逆向自实名、有据可查的部署"),
    'ja': ('ガイド ·',
           "**{g}** ガイド · **{s}** ステージ · すべてのパターンは実名・実証済みの導入から逆算"),
    'pt': ('guias ·',
           "**{g}** guias · **{s}** estágios · todo padrão derivado de uma implantação nomeada e documentada"),
}

GUIDE_LINK = re.compile(r'guides/[a-z0-9/-]+\.mdx?\b')

def guide_links(md):
    return sorted(set(GUIDE_LINK.findall(md)))

def curriculum_counts():
    guides = sorted((ROOT / 'guides').glob('*.md'))
    curriculum = (ROOT / 'CURRICULUM.md').read_text()
    guide_section = re.search(r'^## Guides\n(.*?)(?=^## )', curriculum, re.M | re.S)
    stages = len(re.findall(r'^### ', guide_section.group(1), re.M)) if guide_section else 0
    return {'guides': len(guides), 'stages': stages}

def stats_line(c):
    return (f"**{c['bots']}** documented Bot deployments · **{c['enterprise']}** enterprise case studies · "
            f"**{c['products']}** shipped products · **{c['tools']}** tools & integrations · **{c['reports']}** field reports")

# Localized stats-line templates and the anchor that identifies the stats <sub> line.
STATS = {
    'zh': ('Bot 部署',
           "**{b}** 个有据可查的 Bot 部署 · **{e}** 个企业案例 · **{p}** 个已发布产品 · **{t}** 个工具与集成 · **{r}** 篇实战报告"),
    'ja': ('Bot 導入',
           "**{b}** 件の実証済み Bot 導入 · **{e}** 件のエンタープライズ事例 · **{p}** 件の公開プロダクト · **{t}** 件のツール・統合 · **{r}** 件の実践レポート"),
    'pt': ('implantações de Bot',
           "**{b}** implantações de Bot documentadas · **{e}** casos corporativos · **{p}** produtos lançados · **{t}** ferramentas e integrações · **{r}** relatos de campo"),
    'es': ('despliegues de Bot',
           "**{b}** despliegues de Bot documentados · **{e}** casos empresariales · **{p}** productos lanzados · **{t}** herramientas e integraciones · **{r}** informes de campo"),
    'de': ('Bot-Deployments',
           "**{b}** dokumentierte Bot-Deployments · **{e}** Enterprise-Fallstudien · **{p}** veröffentlichte Produkte · **{t}** Tools & Integrationen · **{r}** Praxisberichte"),
}

def rewrite_stats(t, anchor, new_line):
    """Replace stats lines containing anchor, collapsing accidental duplicates."""
    pat = re.compile(r'^<sub>(?=[^\n]*\*\*\d+\*\*)[^\n]*' + re.escape(anchor) + r'[^\n]*</sub>$', re.M)
    replacement = '<sub>' + new_line + '</sub>'
    matches = list(pat.finditer(t))
    if not matches:
        return t, False
    parts, last, emitted = [], 0, False
    for match in matches:
        parts.append(t[last:match.start()])
        if not emitted:
            parts.append(replacement)
            emitted = True
        last = match.end()
    parts.append(t[last:])
    rewritten = ''.join(parts)
    return rewritten, rewritten != t

def urls(md):
    return set(re.findall(r'https?://[^)\s>]+', md))

def main():
    en = (ROOT / 'README.md').read_text()
    c = counts(en)
    expected = stats_line(c)
    print(f"true counts: {c}")

    drift = []
    stat_re = re.compile(r'\*\*\d+\*\* documented Bot deployments · \*\*\d+\*\* enterprise case studies · \*\*\d+\*\* shipped products · \*\*\d+\*\* tools & integrations · \*\*\d+\*\* field reports')

    for f in ['README.md'] + [f'README.{l}.md' for l in LANGS]:
        p = ROOT / f
        if not p.exists():
            drift.append(f'{f}: missing file'); continue
        t = p.read_text()
        if f == 'README.md':
            if expected not in t:
                if '--write' in sys.argv:
                    t = stat_re.sub(expected, t); p.write_text(t)
                else:
                    drift.append(f'{f}: stats line stale')
        else:
            lang = f.split('.')[1]
            anchor, tmpl = STATS[lang]
            want = tmpl.format(b=c['bots'], e=c['enterprise'], p=c['products'],
                               t=c['tools'], r=c['reports'])
            t2, changed = rewrite_stats(t, anchor, want)
            if changed:
                if '--write' in sys.argv:
                    p.write_text(t2)
                else:
                    drift.append(f'{f}: stats line stale')

    # index.html stat numbers
    idx = (ROOT / 'docs/index.html').read_text()
    for key, label in [('bots', 'Bot deployments'), ('enterprise', 'Enterprise cases'),
                       ('products', 'Shipped products'), ('tools', 'Tools &amp; integrations'),
                       ('reports', 'Field reports')]:
        pat = re.compile(r'(<div class="stat"><b>)(\d+)(</b><span[^>]*>' + re.escape(label) + r'</span>)')
        m = pat.search(idx)
        if m and int(m.group(2)) != c[key]:
            if '--write' in sys.argv:
                idx = pat.sub(r'\g<1>' + str(c[key]) + r'\g<3>', idx)
            else:
                drift.append(f'index.html: {label} = {m.group(2)}, want {c[key]}')
    # section "All N →" links + "N published case studies" sub in index.html
    for key, ikey in [('bots', 's.dep.more'), ('enterprise', 's.ent.more'), ('tools', 's.tools.more')]:
        pat = re.compile(r'(data-i18n="' + ikey + r'"[^>]*>All )(\d+)( →<)')
        m = pat.search(idx)
        if m and int(m.group(2)) != c[key]:
            if '--write' in sys.argv:
                idx = pat.sub(lambda m: m.group(1) + str(c[key]) + m.group(3), idx)
            else:
                drift.append(f'index.html: {ikey} = {m.group(2)}, want {c[key]}')
    pat = re.compile(r'(data-i18n="s\.ent\.sub"[^>]*>)(\d+)( published case studies)')
    m = pat.search(idx)
    if m and int(m.group(2)) != c['enterprise']:
        if '--write' in sys.argv:
            idx = pat.sub(lambda m: m.group(1) + str(c['enterprise']) + m.group(3), idx)
        else:
            drift.append(f"index.html: s.ent.sub = {m.group(2)}, want {c['enterprise']}")
    (ROOT / 'docs/index.html').write_text(idx) if '--write' in sys.argv else None

    # same counts inside i18n.js (first digit in each count-bearing key)
    KEY_COUNTS = {'s.dep.more': 'bots', 's.ent.more': 'enterprise', 's.ent.sub': 'enterprise',
                  's.tools.more': 'tools', 's.prod.more': 'products'}
    i18n_path = ROOT / 'docs/assets/i18n.js'
    i18n = i18n_path.read_text()
    for key, ck in KEY_COUNTS.items():
        want = c[ck]
        pat = re.compile(r"('" + re.escape(key) + r"':'[^'0-9]*?)(\d+)")
        def repl(mo):
            if int(mo.group(2)) != want:
                if '--write' not in sys.argv:
                    drift.append(f'i18n.js: {key} = {mo.group(2)}, want {want}')
                return mo.group(1) + str(want)
            return mo.group(0)
        i18n = pat.sub(repl, i18n)
    if '--write' in sys.argv:
        i18n_path.write_text(i18n)

    # machine-readable export: regenerate docs/registry.json whenever README truth moved
    if '--write' in sys.argv:
        import subprocess
        subprocess.run([sys.executable, str(ROOT / 'tools/export_registry.py')], check=True)

    # curriculum stats + guide-link parity
    cc = curriculum_counts()
    print(f"curriculum counts: {cc}")
    for lang in ('en',) + tuple(LANGS):
        filename = 'CURRICULUM.md' if lang == 'en' else f'CURRICULUM.{lang}.md'
        path = ROOT / filename
        if not path.exists():
            drift.append(f'{filename}: missing file')
            continue
        text = path.read_text()
        anchor, template = CURRICULUM_STATS[lang]
        want = template.format(g=cc['guides'], s=cc['stages'])
        text2, changed = rewrite_stats(text, anchor, want)
        if changed:
            if '--write' in sys.argv:
                path.write_text(text2)
            else:
                drift.append(f'{filename}: stats line stale')

    curriculum_en = (ROOT / 'CURRICULUM.md').read_text()
    en_guide_links = guide_links(curriculum_en)
    for lang in LANGS:
        path = ROOT / f'CURRICULUM.{lang}.md'
        if not path.exists():
            continue
        lang_links = set(guide_links(path.read_text()))
        for guide in en_guide_links:
            want = f'guides/{lang}/' + guide.split('/')[-1]
            if want not in lang_links:
                drift.append(f'CURRICULUM.{lang}.md: missing {want}')
        for guide in lang_links:
            if guide.startswith(f'guides/{lang}/') and not (ROOT / guide).exists():
                drift.append(f'missing file: {guide}')

    # link parity: every en URL must exist in each lang README
    en_urls = urls(en) - {'https://till3005.github.io/built-with-devin/'}
    for lang in LANGS:
        t = (ROOT / f'README.{lang}.md').read_text()
        missing = [u for u in en_urls if u not in t]
        for u in missing[:20]:
            drift.append(f'README.{lang}.md: missing link {u}')

    # i18n key parity: every language dict in i18n.js must hold the same keys
    i18n = (ROOT / 'docs/assets/i18n.js').read_text()
    keysets = {}
    for m in re.finditer(r"^(\w+): \{\n(.*?)\n\}", i18n, re.S | re.M):
        keysets[m.group(1)] = set(re.findall(r"'([\w.]+)'\s*:", m.group(2)))
    base_lang = next(iter(keysets), None)
    for lang, ks in keysets.items():
        if lang == base_lang:
            continue
        missing = keysets[base_lang] - ks
        extra = ks - keysets[base_lang]
        for k in sorted(missing | extra):
            drift.append(f'i18n.js: {lang} key mismatch: {k}')

    if drift:
        print('\n'.join('DRIFT: ' + d for d in drift))
        sys.exit(1)
    print('in sync')

if __name__ == '__main__':
    main()
