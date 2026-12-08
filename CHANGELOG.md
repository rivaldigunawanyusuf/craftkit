# Changelog

All notable changes to CraftKit are recorded in this file using Semantic Versioning.

## 1.2.0 (2026-12-08)

### Added

- Added [skills/craftkit/references/motion-and-animation.md](skills/craftkit/references/motion-and-animation.md) defining timing tiers for editorial showcases vs operational dashboards, compositor-only properties (`opacity`, `transform`, `translate`, `scale`, `clip-path`, `mask-image`), `scaleX`/`scaleY` meter bars, smooth image loading and `out-in` media swaps, accessible WCAG 2.2.2 Pause/Play carousel controls, SSR-safe scroll reveals paired with native `@supports ((animation-timeline: view()) and (animation-range: entry))`, top-layer `<dialog>` and `::backdrop` `@starting-style` + `transition-behavior: allow-discrete` transitions, and safe `prefers-reduced-motion: reduce` behavior.
- Added [CHANGELOG.md](CHANGELOG.md) and [CONTRIBUTING.md](CONTRIBUTING.md) to document release history and contribution rules cleanly.
- Updated [skills/craftkit/scripts/skill_lint.py](skills/craftkit/scripts/skill_lint.py) to check manifest version parity across `plugin.json` and `.claude-plugin/plugin.json` and lint `CHANGELOG.md` and `CONTRIBUTING.md`.

### Changed

- Updated [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) Pillar 1 (`Purposeful motion and transitions`) and Pre-Delivery Verification (checking `prefers-reduced-motion: reduce` and settled images/transitions).
- Updated [rules/AGENTS.md](rules/AGENTS.md) UI context triggers to require GPU-composited motion, panel/image/dialog transitions, and reduced-motion parity.
- Expanded [README.md](README.md) with reference tables, installation and update paths, progressive disclosure architecture, and CLI script documentation.
- Updated `plugin.json` and `.claude-plugin/plugin.json` descriptions and keywords.

## 1.1.0 (2026-12-08)

### Added

- Added [skills/craftkit/references/product-patterns.md](skills/craftkit/references/product-patterns.md) covering executive KPIs without developer vanity metrics, grouped admin navigation, multi-portal privacy separation, native `<dialog>` confirmation guardrails, `.xlsx`/`.pdf`/`.csv` exports paired with validated CSV imports, curated library and A-Z glossary hubs with moderation queues, metered channel cost calculators, Light/Dark/System theme parity, and demo credential ergonomics.

### Changed

- Expanded [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) Pillar 2 and Pillar 4 (including single-source `<main>` shell clearance and media badge zoning) alongside matching always-on summaries in [rules/AGENTS.md](rules/AGENTS.md) and [README.md](README.md).

## 1.0.0 (2026-12-04)

### Added

- Initial clean-room public release of CraftKit (`plugin.json`, `.claude-plugin/plugin.json`, `assets/logo.svg`, `LICENSE`).
- Created [rules/AGENTS.md](rules/AGENTS.md) and [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) with 5 engineering craft pillars and 5 core references (`accessibility-wcag.md`, `code-comments.md`, `design-tokens.md`, `responsive-and-cwv.md`, `writing-and-copy.md`).
- Added Python 3 standard-library utilities: [skills/craftkit/scripts/contrast_audit.py](skills/craftkit/scripts/contrast_audit.py) and [skills/craftkit/scripts/skill_lint.py](skills/craftkit/scripts/skill_lint.py).
