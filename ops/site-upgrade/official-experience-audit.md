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
