# Changelog

All notable changes to CraftKit are recorded in this file using Semantic Versioning.

## 2.5.0 (2026-12-19)

### Added

- Added [skills/craftkit/references/infra-and-db.md](skills/craftkit/references/infra-and-db.md) covering relational database pooling, concurrent indexing, expand-and-contract migrations, hardened multi-stage containers, orchestration HA/probes/security contexts, and deterministic stack-level CI scanners.

### Changed

- Updated [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) within the L1 byte budget to route all 24 reference modules.
- Updated [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` to `v2.5.0`.

## 2.4.0 (2026-12-19)

### Added

- Added [skills/craftkit/references/minimal-change.md](skills/craftkit/references/minimal-change.md) defining the 6-step smallest-complete-change ladder, assumption surfacing, surgical diff rules, deferred `shortcut:` markers, operating intensity levels, and non-negotiable safety floor.
- Added [skills/craftkit/references/debugging-and-tdd.md](skills/craftkit/references/debugging-and-tdd.md) defining 4-phase root-cause debugging with the three-fix stop rule, Red-Green-Refactor TDD, and the fresh-evidence pre-completion verification gate.
- Added [skills/craftkit/references/code-review.md](skills/craftkit/references/code-review.md) defining two-axis parallel diff review (Standards with 12 refactoring smells vs Spec conformance) with separate unranked reporting.
- Added [skills/craftkit/references/session-workflows.md](skills/craftkit/references/session-workflows.md) defining explicit-request design interrogation (kept separate from the default inline 5-line Brief) and temporary-directory long-session handoffs with staleness warnings and secret redaction.
- Added [skills/craftkit/references/react-performance.md](skills/craftkit/references/react-performance.md) defining prioritized performance rules for async waterfalls, bundle size control, SSR/RSC caching and prop boundaries, client fetching/storage, re-render hygiene, and hot-path JavaScript.

### Changed

- Updated [rules/AGENTS.md](rules/AGENTS.md) and [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) within strict L0/L1 byte budgets to route demand-driven tasks across all 23 reference modules without overlap.
- Updated [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` to `v2.4.0`.

## 2.3.0 (2026-12-11)

### Added

- Added [skills/craftkit/references/vector-design-systems.md](skills/craftkit/references/vector-design-systems.md) defining scope-tiered (`Tier S` / `Tier M` / `Tier L`) vector canvas UI architecture, responsive reflow specs, auto-layout hygiene (`fill: "none"` wrappers, safe wrapping sizing, `tnum`, narrow-width chip budgeting), chunked batching discipline, and an audit-first pre-save QA gate.
- Added [skills/craftkit/scripts/vector_audit.py](skills/craftkit/scripts/vector_audit.py) (zero-dependency Python 3 document-tree JSON auditor with `--expected-frames`, `--max-overflow`, `--max-hclip`, and `--json`) to detect frame count mismatches, leftover templates, sibling overlaps, zero-dimension non-dividers, copy defects, horizontal clips, and parent-child overflows before rendering screenshots.
- Added the WCAG 2.2 AA `Enterprise Cobalt` palette ramp (`#0c66e4`, `#172b4d`, `#f7f8f9`, `#ffffff`, plus dark ramp `#161a1d` / `#1d2125`) and `Plus Jakarta Sans` + `Inter` + `JetBrains Mono` B2B SaaS pairing to [skills/craftkit/references/design-tokens.md](skills/craftkit/references/design-tokens.md).

### Changed

- Enriched [skills/craftkit/references/product-patterns.md](skills/craftkit/references/product-patterns.md) with scope-gated 4-pillar SaaS product completeness, [skills/craftkit/references/visual-media.md](skills/craftkit/references/visual-media.md) with flat editorial vector illustration guidance and image-generation QA hygiene, and [skills/craftkit/references/writing-and-copy.md](skills/craftkit/references/writing-and-copy.md) with 6-group anti-cliche copywriting rules, single-sighting vs cluster severity thresholds, a 4-step rewrite and survivor-audit loop, shared-context reply calibration, informal-register protection, natural domain language, and raw-token hygiene rules.
- Strengthened [skills/craftkit/references/rtl-and-i18n.md](skills/craftkit/references/rtl-and-i18n.md) with Hebrew metrics/prefix/geresh rules and CJK (`ko`/`ja`/`zh`) typography and line-breaking specs, [skills/craftkit/references/visual-audit.md](skills/craftkit/references/visual-audit.md) with 1-3 liveliness dials, owner-conflict resolution, direct-source editing, and theme-parity guardrails, [skills/craftkit/references/accessibility-wcag.md](skills/craftkit/references/accessibility-wcag.md) with WCAG 2.2 focus-not-obscured, dragging alternatives, and 24px/44px target floors, [skills/craftkit/references/responsive-and-cwv.md](skills/craftkit/references/responsive-and-cwv.md) and [skills/craftkit/references/security-and-privacy.md](skills/craftkit/references/security-and-privacy.md) with fluid grid tracks, web document/runtime baselines, and HTTPS/SRI defaults, and [skills/craftkit/references/reference-replication.md](skills/craftkit/references/reference-replication.md) with clean-deliverable hygiene and `4x` SVG inspection.
- Optimized [rules/AGENTS.md](rules/AGENTS.md) and [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) to keep narrow and single-frame vector UI tasks surgical without triggering multi-page scaffolds, and removed third-party product/brand mentions across skills, references, scripts, and manifests (enforced in [skills/craftkit/scripts/skill_lint.py](skills/craftkit/scripts/skill_lint.py)).
- Updated [README.md](README.md), `plugin.json`, and `.claude-plugin/plugin.json` to `v2.3.0`.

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
