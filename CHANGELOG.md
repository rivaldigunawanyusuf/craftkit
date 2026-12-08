# Changelog

All notable changes to CraftKit are recorded in this file using Semantic Versioning.

## 2.2.1 (2026-12-08)

### Changed

- Replaced the blanket L0 checklist in [rules/AGENTS.md](rules/AGENTS.md) with a strict two-mode gate (`1,154` bytes): Mode 1 keeps CraftKit inactive by default on small bugfixes, API updates, and routine maintenance so edits stay surgical without unrequested UI, animation, or refactoring churn; Mode 2 triggers [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) automatically only for new projects, new features/screens/scenes, audits, or explicit optimization/polish requests.
- Aligned [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md), [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` to `v2.2.1`.

## 2.2.0 (2026-12-08)

### Added

- Added [skills/craftkit/references/reference-replication.md](skills/craftkit/references/reference-replication.md) covering 1:1 faithful screen/URL reproduction and measured `DESIGN.md` extraction (data-only input guardrails, partial-screenshot honesty, crisp inline SVG icon checks, measured media placeholders, and `90%`/`110%` zoom verification).

### Changed

- Strengthened [skills/craftkit/references/writing-and-copy.md](skills/craftkit/references/writing-and-copy.md) with structural tell catalogs, voice preservation and sample-cadence matching, cluster thresholds, rewrite modes (`Pasted`, `File`, `Embedded`), and prompt-injection data isolation.
- Strengthened [skills/craftkit/references/code-comments.md](skills/craftkit/references/code-comments.md) with signature-echo and block-end deletion rules plus the 1-to-2 line constraint on valid comments.
- Strengthened [skills/craftkit/references/accessibility-wcag.md](skills/craftkit/references/accessibility-wcag.md), [skills/craftkit/references/responsive-and-cwv.md](skills/craftkit/references/responsive-and-cwv.md), and [skills/craftkit/references/visual-audit.md](skills/craftkit/references/visual-audit.md) with unrounded contrast checks, `200%` text-zoom/on-screen keyboard reflow, base-layer pointer cursor parity, content-driven multi-state breakpoints, and trust-claim vs sample-data separation.
- Updated [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md), [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v2.2.0`.

## 2.1.1 (2026-12-08)

### Changed

- Added explicit scope-discipline rules ("no unsolicited enhancements" and "domain-scoped floor") to [rules/AGENTS.md](rules/AGENTS.md) and [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) so bugfixes, API tweaks, and small maintenance updates stay strictly surgical without injecting unrequested animations, layout redesigns, or unrelated refactors.
- Updated [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v2.1.1`.

## 2.1.0 (2026-12-08)

### Changed

- Re-engineered CraftKit into a strict L0 -> L1 -> L2 token-efficient loading architecture without dropping any engineering standard or reference detail:
  - Compressed [rules/AGENTS.md](rules/AGENTS.md) (L0 always-on router) by over 40% with an explicit skip-read rule so routine bugfixes, copy edits, and simple CRUD tasks apply core invariants directly without opening `SKILL.md` or `references/`.
  - Compressed [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) (L1 kernel) by over 50%, replacing multi-file domain bundles with a 1-to-1 Task-to-Reference lookup table and a strict 1-to-2 reference file budget per task.
- Added automated byte and line token-budget gates (`<= 1,600` bytes / `<= 30` lines for `rules/AGENTS.md` and `<= 6,600` bytes for `skills/craftkit/SKILL.md`) to [skills/craftkit/scripts/skill_lint.py](skills/craftkit/scripts/skill_lint.py).
- Updated [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v2.1.0`.

## 2.0.0 (2026-12-08)

### Added

- Expanded CraftKit from web UI craft to a universal software engineering craftsmanship suite covering websites, web apps, mobile apps, desktop applications, games, interactive 2D/3D creative works, backend services, and CLI tools.
- Added [skills/craftkit/references/cross-platform-and-games.md](skills/craftkit/references/cross-platform-and-games.md) covering mobile safe areas, thumb zones, haptics, desktop HiDPI/command palettes/undo stacks, game feel (fixed-timestep decoupling, value/silhouette clarity, diegetic HUDs, controller/input remapping, audio mixing, photosensitivity toggles), and CLI stream/exit conventions.
- Added [skills/craftkit/references/systems-performance.md](skills/craftkit/references/systems-performance.md) covering profiling discipline, `60`/`120fps` frame budgets, allocation-free hot loops, GPU texture compression and batching, bounded caches, file/level streaming, worker offloading, `N+1` query avoidance, and battery stewardship.
- Added [skills/craftkit/references/security-and-privacy.md](skills/craftkit/references/security-and-privacy.md) covering strict trust-boundary validation, parameterized SQL and injection prevention, default-deny authorization, server-authoritative game state, isolated WebView IPC bridges, secret management, dependency lockfiles, and PII log redaction.
- Added [skills/craftkit/references/software-architecture.md](skills/craftkit/references/software-architecture.md) covering pure domain-core separation, explicit finite state modeling, pragmatic YAGNI, structured error handling, and versioned idempotent schema migrations.
- Added [skills/craftkit/references/reliability-and-testing.md](skills/craftkit/references/reliability-and-testing.md) covering bounded timeouts, jittered retries, atomic temp-and-rename persistence, autosave/undo recovery, top-level error boundaries, testing strategy across UI/backend/games, and safe structured observability.

### Changed

- Reorganized [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) around 7 cross-domain pillars and a Domain & Reference Routing table linking all 16 reference modules.
- Updated [rules/AGENTS.md](rules/AGENTS.md) with 5 compact cross-domain always-on triggers.
- Enhanced [skills/craftkit/scripts/skill_lint.py](skills/craftkit/scripts/skill_lint.py) to enforce reference-module coverage in `SKILL.md` and `README.md`, `rules/AGENTS.md` line limits, zero spaced `--`, and zero decorative emojis in markdown prose.
- Updated [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v2.0.0`.

## 1.4.0 (2026-12-08)

### Added

- Added [skills/craftkit/references/performance-optimization.md](skills/craftkit/references/performance-optimization.md) covering `AVIF`/`WebP` `<picture>` negotiation, responsive `srcset`/`sizes` generation, simultaneous stacked media crossfades, `saveData`-aware idle and hover `img.decode()` warming, `fetchpriority` discipline, selective `content-visibility: auto` containment, `50ms` INP task yielding, HTTP cache headers, and Brotli/Gzip compression.

### Changed

- Updated [skills/craftkit/references/motion-and-animation.md](skills/craftkit/references/motion-and-animation.md) to replace sequential `out-in` media swaps with simultaneous stacked crossfades (`z-index: 2` over `z-index: 1`) and decouple ambient CSS animations (`type="transition"`) from `<Transition>` wrappers.
- Updated [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md), [skills/craftkit/references/responsive-and-cwv.md](skills/craftkit/references/responsive-and-cwv.md), [rules/AGENTS.md](rules/AGENTS.md), [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v1.4.0`.

## 1.3.0 (2026-12-08)

### Added

- Added [skills/craftkit/references/visual-audit.md](skills/craftkit/references/visual-audit.md) with 3-tier audit triage, an ordered 8-layer visual polish pass (spacing, surface discipline, icons, numeric/copy hygiene, typography, hero composition, data-visualization hierarchy, and motion restraint), and a product substitution check.
- Added [skills/craftkit/references/visual-media.md](skills/craftkit/references/visual-media.md) covering visual necessity rules, scene heroes with open copy space, coded product previews, art direction guides, consent-gated generation prompts, CSS mask edge blending, and throttled `IntersectionObserver`-paused canvas treatments.
- Added [skills/craftkit/references/rtl-and-i18n.md](skills/craftkit/references/rtl-and-i18n.md) covering flow-relative logical CSS properties, selective directional icon mirroring, `<bdi>` bidirectional isolation, single numeral system formatting, zero-tracking connected script typography, and verbatim quoted text integrity.
- Expanded [skills/craftkit/references/design-tokens.md](skills/craftkit/references/design-tokens.md) with the WCAG 2.2 AA verified `Deep Ink` light/dark ramp, shell navigation density metrics, typeface pairing options, button heights, dark inner top-edge highlights, and display-to-meta type scale.

### Changed

- Upgraded [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) to the 5-line Product Design Brief, 3-tier honest audit triage, focused single-moment richness rules, chart and stat-card hierarchy, RTL cross-references, and product distinctiveness verification.
- Updated [rules/AGENTS.md](rules/AGENTS.md), [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` for `v1.3.0`.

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
