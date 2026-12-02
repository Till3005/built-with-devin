# Official source and experience audit

Scope: every public claim, product capability, guide claim, visual pattern, motion pattern, responsive behavior, and accessibility behavior on the site.

Rule: official product facts need an official first-party reference (`docs.devin.ai`, `devin.ai`, `learndevin.com`, `cognition.com`, or Cognition-owned GitHub). Community outcomes may use community evidence, but must be labeled as evidence rather than product authority.

## Audit dimensions

1. Content truth: product surfaces, dates, numbers, limits, permissions, pricing, templates, releases.
2. Source coverage: every curriculum guide and coverage row has a first-party product reference where one exists.
3. Information architecture: homepage, curriculum index, guide pages, registry sections, deep dives, footer/navigation.
4. Visual design: typography, spacing, color, contrast, brand use, layout density, responsive behavior.
5. Motion: hero animation, card transitions, scroll states, reduced-motion behavior, performance.
6. Accessibility: keyboard navigation, focus visibility, semantic headings, alt text, contrast, skip links.
7. Internationalization: English, 中文, 日本語, Português parity and native phrasing.

## Method

- Build an inventory of official reference pages from `https://docs.devin.ai/llms.txt` and official product/blog pages.
- Compare every site claim and guide section against the closest first-party page.
- Record mismatches as `wrong`, `unsupported`, `stale`, `community-evidence`, or `no-official-equivalent`.
- Upgrade design and motion only after inspecting the live official site and docs at multiple widths.

## 2026-12-03 implementation pass

### Verified reference observations

Live review of `https://devin.ai` showed these reusable public-site patterns:

- Large product-interface evidence dominates the hero instead of an abstract decorative object.
- Supporting proof appears as small floating cards with concise labels and concrete numbers.
- The page uses generous whitespace, muted secondary text, black pill primary actions, hairline separators, and customer/evidence logos rather than heavy card walls.
- Scroll motion is restrained: layered evidence moves or reveals without large color changes or disruptive transitions.
- Official documentation and product surfaces are linked directly from relevant claims.

### Local gaps found

- The homepage hero used a static abstract mark with no evidence density.
- Existing facts were strong, but the first viewport did not expose the first-party pages behind the Bot claims.
- The footer grid had not been adjusted for the added official-reference column.
- Official URL drift detection needed a maintained inventory plus explicit exceptions for dynamic/localized official pages.
- Motion existed in scroll reveals, counters and mode switching, but the 3D hero itself was completely static.

### Changes implemented

- Added three concise evidence cards to the homepage hero, each linking to a first-party page: Android Bot results, Bot templates, and Bot mechanics documentation.
- Added quiet floating/hover motion to evidence cards and reduced-motion fallbacks.
- Added restrained idle and pointer motion to the 3D brand mark, disabled for `prefers-reduced-motion`.
- Fixed the footer grid for the official-reference column.
- Added cache-busted stylesheet references for the static pages touched in this pass.
- Added `tools/audit_site_sources.py` to CI; it checks 271 first-party references across 28 public files against the official inventory and the verified dynamic/localized URL list.

- 2026-12-03 numeric spot-check: official Bot template marketplace now renders 22 templates (3 featured + 19 additional); site/template counts updated from stale 16/18 and missing CI Doctor, Customer Lead, PR Shepherd, Release Tester rows added.

### Remaining audit queue

- Claim-by-claim numeric verification for enterprise case studies and community outcomes.
- Full four-language editorial review beyond key parity.
- Multi-width visual verification of guide pages and economics ledger.
- Archive of the old curriculum repository after owner action.
