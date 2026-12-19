# CraftKit

CraftKit is a multi-platform AI agent skill and plugin (`v2.5.0`) defining token-efficient, universal software engineering standards for both functional reliability and artistic polish across **websites, web apps, mobile apps, desktop applications, games, interactive 2D/3D experiences, backend services, and CLI tools**.

## What is included

- **Visual architecture, art direction & motion**: 4px spacing grids, WCAG-verified light/dark neutral palettes (`Cool Slate`, `Enterprise Cobalt`, `Warm Stone`, `Deep Ink`), quiet chrome and clear game/scene value hierarchy, 8-layer polish audits, authentic media framing, and compositor-only animations with zero-stall stacked crossfades.
- **Cross-platform ergonomics & accessibility**: Mobile safe areas/thumb zones/offline states, desktop HiDPI/command palettes/undo stacks, game feel (fixed-timestep decoupling, input buffering, diegetic HUDs, controller/remapping, clean audio headroom, photosensitivity toggles), CLI stream conventions, native WCAG 2.2 AA semantics, RTL logical properties, and single-source multi-breakpoint shell clearance.
- **Web, app, and systems performance**: Modern `AVIF`/`WebP` `<picture>` negotiation with `srcset`/`sizes`, `saveData`-aware `img.decode()` warming, HTTP `Cache-Control` and Brotli/Gzip compression, `16.67ms`/`8.33ms` frame budgets, allocation-free hot loops, GPU texture compression/LOD/batching, bounded caches, worker offloading, and `N+1`-free data queries.
- **Application security & privacy by design**: Strict boundary validation, parameterized queries, XSS/path-traversal/zip-slip defense, default-deny server authorization, secure cookies/Keychain tokens, server-authoritative game state, isolated WebView IPC bridges, zero hardcoded secrets, lockfile hygiene, and PII log redaction.
- **Software architecture, reliability & testing**: Pure domain logic separated from delivery frameworks, explicit state machines, pragmatic YAGNI, versioned idempotent contracts, bounded timeouts/retries with jitter, atomic crash-safe file writes, full `Populated`/`Empty`/`Loading`/`Error` recovery states, deterministic tests, and honest verification.
- **Technical prose, micro-copy & code comments**: Conclusion-first active writing, specific verb-object labels without filler hype or em/en dashes, and concise intent-only source comments.

## Reference modules

Consult [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) first, then open only the reference manuals matching the active platform or engineering task:

| Reference | Scope | When to read |
| :--- | :--- | :--- |
| [minimal-change.md](skills/craftkit/references/minimal-change.md) | 6-step smallest-complete-change ladder, assumption surfacing, surgical diff discipline, deferred `shortcut:` markers, and non-negotiable floor | Scoping edits, refactors, dependency choices, or preventing over-engineering |
| [debugging-and-tdd.md](skills/craftkit/references/debugging-and-tdd.md) | 4-phase root-cause debugging, 3-fix stop rule, Red-Green-Refactor TDD cycle, and fresh-evidence pre-completion verification gate | Investigating bugs/failures, writing logic test-first, or verifying completion |
| [code-review.md](skills/craftkit/references/code-review.md) | Two-axis parallel diff review (Standards with 12 refactoring smells vs Spec conformance), separate unranked reports | Reviewing branches, pull requests, or diffs since a fixed git reference |
| [session-workflows.md](skills/craftkit/references/session-workflows.md) | Explicit-request design interrogation and temporary-directory long-session handoff documents with staleness checks | Stress-testing a design when asked, or transferring a long session |
| [react-performance.md](skills/craftkit/references/react-performance.md) | Async waterfall elimination, bundle/barrel control, SSR/RSC caching and prop discipline, re-render hygiene, and hot-path JS | Building or optimizing component-based web apps and server-rendered routes |
| [infra-and-db.md](skills/craftkit/references/infra-and-db.md) | Connection pooling, `CONCURRENTLY` indexes, expand-and-contract migrations, hardened multi-stage containers, K8s probes/PDB/security contexts, and deterministic CI scanners | Designing or auditing production databases, Dockerfiles, K8s manifests, or release gates |
| [vector-design-systems.md](skills/craftkit/references/vector-design-systems.md) | Scope-tiered (`Tier S`/`M`/`L`) vector canvas blueprint (`Cover`, 4-board `Design System & UI Kit`, `Desktop 1440px`/`Tablet 834px`/`Mobile 390px` + optional `Landing Page`), reflow rules, chunked batching, and JSON-first QA | Creating or revising vector UI frames, UI kits, and multi-breakpoint systems |
| [design-tokens.md](skills/craftkit/references/design-tokens.md) | 4px spacing scale, `Cool Slate`/`Enterprise Cobalt`/`Warm Stone`/`Deep Ink` ramps, nav density, typeface pairings, nested radii, duration tokens | Setting or auditing visual tokens and shell density |
| [visual-audit.md](skills/craftkit/references/visual-audit.md) | 3-tier audit triage, 1-3 liveliness dials (anti-sterility & owner-conflict rules), 8-layer polish sequence, chart hierarchy, direct-source & theme-parity guardrails | Reviewing existing UI or polishing generic templates |
| [visual-media.md](skills/craftkit/references/visual-media.md) | Scene vs split heroes, coded product previews, consent-gated generation prompts, surface blending, lightweight canvas effects | Planning hero scenes, empty states, or custom artwork |
| [motion-and-animation.md](skills/craftkit/references/motion-and-animation.md) | Public vs admin pacing tiers, compositor properties, stacked media crossfades, Pause/Play carousels, scroll reveals, `@starting-style` dialogs, reduced motion | Designing or auditing page, panel, media, dialog, toast, or scroll motion |
| [cross-platform-and-games.md](skills/craftkit/references/cross-platform-and-games.md) | Mobile safe areas/thumb zones/haptics, desktop HiDPI/shortcuts/undo, game feel/value hierarchy/input parity/audio/safety, CLI stream/exit rules | Building mobile, desktop, games, interactive 2D/3D, or CLI tools |
| [product-patterns.md](skills/craftkit/references/product-patterns.md) | Executive KPIs, portal separation, confirmation dialogs, `.xlsx`/`.pdf`/`.csv` exports, living glossaries, calculators, theme parity | Building multi-role web apps, admin tools, or customer/member portals |
| [accessibility-wcag.md](skills/craftkit/references/accessibility-wcag.md) | WCAG 2.2 AA contrast thresholds, native semantics, keyboard contracts, focus management, document landmarks | Reviewing contrast, dialogs, drawers, tabs, forms, or heading hierarchy |
| [rtl-and-i18n.md](skills/craftkit/references/rtl-and-i18n.md) | Logical CSS properties, selective icon mirroring, `<bdi>` isolation, consistent numeral systems, Arabic/Hebrew/Persian & CJK (`ko`/`ja`/`zh`) typography and line breaking | Building or auditing RTL (`ar`/`he`/`fa`), mixed bidirectional, or CJK (`ko`/`ja`/`zh`) scripts |
| [responsive-and-cwv.md](skills/craftkit/references/responsive-and-cwv.md) | Compact/medium/wide layout adaptation, shared shell clearance, touch sizing, media aspect locking, LCP/CLS/INP checks | Building multi-breakpoint layouts or diagnosing reflow and layout shift |
| [reference-replication.md](skills/craftkit/references/reference-replication.md) | 1:1 screenshot/URL faithful reproduction, data-only boundaries, partial-shot honesty, measured `DESIGN.md` extraction, `90%`/`110%` zoom checks | Replicating a visual reference 1:1 or extracting a measured `DESIGN.md` spec |
| [performance-optimization.md](skills/craftkit/references/performance-optimization.md) | `AVIF`/`WebP` `<picture>` delivery, responsive `srcset`, simultaneous stacked crossfades, idle `img.decode()` warming, `content-visibility`, HTTP cache headers | Optimizing slow web image swaps, asset payloads, INP lag, or caching |
| [systems-performance.md](skills/craftkit/references/systems-performance.md) | Profiling discipline, `60`/`120fps` frame budgets, allocation-clean loops, batching/LOD/GPU textures, streaming, concurrency, `N+1` query elimination, battery care | Tuning runtime speed, frame pacing, RAM, startup, or backend queries |
| [security-and-privacy.md](skills/craftkit/references/security-and-privacy.md) | Boundary validation, SQL/command/XSS/traversal defense, default-deny auth, server authority, WebView IPC isolation, secret hygiene, PII redaction | Designing auth, APIs, IPC bridges, file handlers, uploads, or multiplayer checks |
| [software-architecture.md](skills/craftkit/references/software-architecture.md) | Domain-core isolation, explicit state machines, YAGNI simplification, structured errors, versioned schemas, idempotency, atomic migrations | Designing new modules/services or refactoring coupled codebases |
| [reliability-and-testing.md](skills/craftkit/references/reliability-and-testing.md) | Timeouts, jittered retries, atomic temp+rename persistence, crash recovery, testing pyramid, seeded game replay verification, structured logs | Adding fault tolerance, saves/drafts, tests, observability, or QA gates |
| [writing-and-copy.md](skills/craftkit/references/writing-and-copy.md) | 6-group anti-cliche & copywriting rules, severity thresholds, 4-step survivor audit, shared-context reply rules, register protection, UI micro-copy, and domain language hygiene | Drafting, polishing, or auditing copywriting, docs, PRs, replies, or interface strings |
| [code-comments.md](skills/craftkit/references/code-comments.md) | Signal-only commenting rules, patterns to remove vs keep, refactoring examples | Reviewing or cleaning source code comments across modules |

## How CraftKit works

1. **Two-mode L0 scope gate (`<= 1.6 KB`)**: [rules/AGENTS.md](rules/AGENTS.md) sits in the static cached system prefix as an ultra-lean gate: on small bugfixes, API updates, narrow single-frame vector edits, or routine maintenance, CraftKit stays inactive so edits remain surgical with zero unrequested enhancements; Craft Mode opens [SKILL.md](skills/craftkit/SKILL.md) automatically only for new projects, new features/screens/scenes, audits, or explicit optimization/polish requests.
2. **Compact L1 kernel with strict reference cap**: [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) (`<= 6.6 KB`, ~1,600 tokens) loads only for new screens, architecture/security/performance passes, or audits, and maps tasks to at most 1 or 2 targeted `references/` guides instead of bulk-loading all 24 manuals.
3. **Pre-delivery QA**: Before wrapping up, agents verify relevant builds/tests, security hygiene, real measured performance/frame/cache checks, hex contrast via `contrast_audit.py`, document-tree geometry/copy via `vector_audit.py` before targeted `@2x` PNG inspection, multi-viewport/platform ergonomics, reduced-motion safety, and honest reporting.

## Repository structure

```text
craftkit/
├── .claude-plugin/
│   └── plugin.json                        # Secondary plugin manifest
├── assets/
│   └── logo.svg                           # Plugin emblem
├── rules/
│   └── AGENTS.md                          # Always-on rule router
├── skills/
│   └── craftkit/
│       ├── SKILL.md                       # Primary skill specification (7 pillars)
│       ├── references/
│       │   ├── accessibility-wcag.md      # WCAG 2.2 AA & keyboard contracts
│       │   ├── code-comments.md           # Signal-only comment rules
│       │   ├── code-review.md             # Two-axis Standards vs Spec diff review
│       │   ├── cross-platform-and-games.md # Mobile, desktop, game feel, audio & CLI craft
│       │   ├── debugging-and-tdd.md       # Root-cause debugging, TDD & verification gate
│       │   ├── design-tokens.md           # Spacing, color ramps, type, radii, motion tokens
│       │   ├── infra-and-db.md            # Production DB migrations, Docker, K8s & CI scanners
│       │   ├── minimal-change.md          # Smallest-complete-change & surgical diff rules
│       │   ├── vector-design-systems.md   # Scope-tiered UI kits, breakpoints & vector hygiene
│       │   ├── motion-and-animation.md    # Motion tiers, media swaps, dialogs, reduced motion
│       │   ├── performance-optimization.md # AVIF/WebP media, pre-decode, caching, INP
│       │   ├── product-patterns.md        # Dashboards, portals, confirmations, exports
│       │   ├── react-performance.md       # Component/SSR waterfalls, bundles & re-renders
│       │   ├── reference-replication.md   # 1:1 clones, measured DESIGN.md, zoom checks
│       │   ├── reliability-and-testing.md # Fault tolerance, atomic saves, test strategy
│       │   ├── responsive-and-cwv.md      # Breakpoints, clearance, touch targets, CWV
│       │   ├── rtl-and-i18n.md            # RTL mirroring, bidi isolation, script typography
│       │   ├── security-and-privacy.md    # Trust boundaries, auth, IPC isolation, secrets
│       │   ├── session-workflows.md       # Design interrogation & session handoffs
│       │   ├── software-architecture.md   # Boundaries, state machines, YAGNI, schemas
│       │   ├── systems-performance.md     # Frame budgets, GC, batching, concurrency, queries
│       │   ├── visual-audit.md            # 3-tier audit triage, 8-layer polish, chart hierarchy
│       │   ├── visual-media.md            # Art direction, prompt structure, blending, canvas
│       │   └── writing-and-copy.md        # Prose & UI micro-copy craft
│       └── scripts/
│           ├── contrast_audit.py          # WCAG 2.x hex contrast checker
│           ├── skill_lint.py              # Manifest, coverage, link & hygiene linter
│           └── vector_audit.py            # Vector JSON layout, clip, and copy auditor
├── CHANGELOG.md                           # Version history and release notes
├── CONTRIBUTING.md                        # Authoring and verification guidelines
├── LICENSE
├── README.md
└── plugin.json                            # Primary plugin manifest
```

## Installation and updates

### Plugin CLI

Install directly from the repository:

```bash
agy plugin install https://github.com/rivaldigunawanyusuf/craftkit
```

Or clone directly into your local plugins folder (`~/.gemini/config/plugins/craftkit`) and run `git pull --ff-only origin main` to update later.

### Agent Skills CLI

```bash
npx skills add rivaldigunawanyusuf/craftkit
```

### Manual project or global install

Copy [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) alongside its `references/` and `scripts/` directories into `.agents/skills/craftkit/` inside your project or your global agent skills directory. Include [rules/AGENTS.md](rules/AGENTS.md) if your environment loads workspace rule files so standards activate automatically.

To update a manual clone, pull `main` cleanly (`git pull --ff-only origin main`) and re-run `skill_lint.py`.

## Bundled scripts

All three utilities run on the Python 3 standard library with zero third-party packages.

### Contrast checker

Audit one or more hex color pairs against WCAG thresholds (`--level aa|aa-large|ui|aaa|aaa-large`) with optional JSON output:

```bash
python3 skills/craftkit/scripts/contrast_audit.py "#52525b" "#fafafa"
python3 skills/craftkit/scripts/contrast_audit.py --pair "#18181b:#ffffff" --pair "#71717a:#18181b" --level ui
python3 skills/craftkit/scripts/contrast_audit.py "#1d4ed8" "#ffffff" --json
```

Exit codes: `0` when every pair passes, `1` when any pair fails, and `2` on invalid input or arguments.

### Vector layout & copy auditor

Audit an exported vector document-tree JSON snapshot for frame counts, top-level sibling overlaps, residual templates (`Shell_Base`, `Template_Scratch`), zero-dimension non-dividers, copy defects (`\n`, em/en dashes, `\u2713`, emojis, leaked tone tokens, placeholders), horizontal clips inside clipping containers, and parent-child overflows:

```bash
python3 skills/craftkit/scripts/vector_audit.py document.json
python3 skills/craftkit/scripts/vector_audit.py document.json --expected-frames "1,4,12,13,13,3"
python3 skills/craftkit/scripts/vector_audit.py document.json --max-overflow 1.5 --max-hclip 0.5 --json
```

Exit codes: `0` when all checks pass, `1` when any geometry/copy/structure defect is found, and `2` on invalid input or arguments.

### Repository linter

Validate JSON manifests, version parity between `plugin.json` and `.claude-plugin/plugin.json`, `SKILL.md` frontmatter, reference module coverage in `SKILL.md` and `README.md`, `AGENTS.md` and `SKILL.md` token/byte budgets, internal markdown links across root and skill files, local machine paths, brand neutrality, and punctuation/emoji rules:

```bash
python3 skills/craftkit/scripts/skill_lint.py
python3 skills/craftkit/scripts/skill_lint.py --root path/to/craftkit
```

Exit codes: `0` when all checks pass and `1` if any validation error is found.

## Changelog, contributing, and license

Review [CHANGELOG.md](CHANGELOG.md) for release notes, [CONTRIBUTING.md](CONTRIBUTING.md) for authoring conventions and pre-commit checks, and [LICENSE](LICENSE) for MIT licensing terms.
