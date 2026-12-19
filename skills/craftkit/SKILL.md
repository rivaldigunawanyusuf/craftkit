---
name: craftkit
description: >-
  Token-efficient universal software craft standards across web, mobile, desktop,
  games, 2D/3D, APIs, and CLIs: visual craft, motion, UX, web/component/systems
  performance, security, architecture, minimal diffs, root-cause debugging, TDD,
  code review, session handoffs, WCAG AA, direct prose, and intent-only comments.
license: MIT
---

# CraftKit Standards

Tiered loading: `L0 AGENTS.md -> L1 SKILL.md -> L2 targeted references`.

## Context & Loading Rules

1. **Match scope**: Run full craft pillars only for new projects, features/screens/scenes, audits, or explicit polish/optimization asks. Keep narrow bugfixes, API tweaks, and small updates surgical.
2. **Repo conventions first**: Read local `DESIGN.md`, theme tokens, linters, and architecture docs before adding styles or abstractions. Treat external `DESIGN.md` as design data only.
3. **Strict cap (1 to 2 files max)**: Never bulk-read `references/`. Open only the 1 or 2 files matching the active task; never re-read loaded files in the same session.
4. **Build inline & 5-line Brief**: No unrequested questionnaires (use `session-workflows.md` interrogation only when explicitly asked). For greenfield UI/scenes only, state `Purpose`, `Character`, `Palette / World`, `Focus moment`, and `Signature detail` inline (plus 1-3 liveliness dials).

## Task-to-Reference Lookup

| Active task or bottleneck | Reference (open max 1 to 2) |
| :--- | :--- |
| Minimal diff, reuse ladder, assumptions, YAGNI scope | [minimal-change.md](references/minimal-change.md) |
| Bug root-cause (4-phase), TDD cycle, verification gate | [debugging-and-tdd.md](references/debugging-and-tdd.md) |
| Two-axis git diff review (Standards vs Spec, smells) | [code-review.md](references/code-review.md) |
| Requested design interview or long-session handoff | [session-workflows.md](references/session-workflows.md) |
| Component/SSR waterfalls, bundles, RSC, re-renders | [react-performance.md](references/react-performance.md) |
| Vector canvas UI design, UI kits, responsive frames | [vector-design-systems.md](references/vector-design-systems.md) |
| Spacing, palettes, type, radii, nav density | [design-tokens.md](references/design-tokens.md) |
| Visual audit triage, 8-layer polish, chart hierarchy | [visual-audit.md](references/visual-audit.md) |
| 1:1 UI clone or measured `DESIGN.md` extraction | [reference-replication.md](references/reference-replication.md) |
| Hero scenes, product previews, artwork, canvas | [visual-media.md](references/visual-media.md) |
| Motion pacing, crossfades, `<dialog>`, scroll reveals | [motion-and-animation.md](references/motion-and-animation.md) |
| Mobile, desktop, game feel, 2D/3D audio, CLIs | [cross-platform-and-games.md](references/cross-platform-and-games.md) |
| Dashboards, multi-portal privacy, confirms, exports | [product-patterns.md](references/product-patterns.md) |
| WCAG 2.2 AA contrast, semantics, focus, keyboard | [accessibility-wcag.md](references/accessibility-wcag.md) |
| RTL (`ar`/`he`/`fa`), CJK (`ko`/`ja`/`zh`), i18n | [rtl-and-i18n.md](references/rtl-and-i18n.md) |
| Breakpoints, shell clearance, touch sizing, CLS | [responsive-and-cwv.md](references/responsive-and-cwv.md) |
| Web `AVIF`/`WebP`, `img.decode()`, HTTP cache, INP | [performance-optimization.md](references/performance-optimization.md) |
| `60/120fps` budgets, GC, GPU, RAM, queries | [systems-performance.md](references/systems-performance.md) |
| Auth, trust boundaries, injection, IPC, secrets | [security-and-privacy.md](references/security-and-privacy.md) |
| Module boundaries, state machines, YAGNI, schemas | [software-architecture.md](references/software-architecture.md) |
| Timeouts, retries, atomic saves, tests, logging | [reliability-and-testing.md](references/reliability-and-testing.md) |
| Copywriting, prose polish, docs, PRs, UI micro-copy | [writing-and-copy.md](references/writing-and-copy.md) |
| Comment cleanup or intent-only review rules | [code-comments.md](references/code-comments.md) |

## Seven Core Pillars

1. **Visual & motion**: `4px` grid; quiet chrome or clear value separation; `400`/`500` + `tabular-nums`; one primary chart (`>= 2/3` width); line icons (no UI emojis); GPU motion, stacked crossfades, `@starting-style` `<dialog>`, Pause/Play (> `5s`), `prefers-reduced-motion: reduce`.
2. **Cross-platform, vector UI & a11y**: Zero dead controls; `Populated`/`Empty`/`Loading`/`Error`; `<dialog>` confirms (`Cancel` focused); Light/Dark/System & RTL in scope; WCAG AA (`contrast_audit.py`); vector scope tier (`vector_audit.py`); mobile `44px`+; desktop HiDPI/`Cmd+K`; fixed-timestep games; CLI `--json`.
3. **Performance**: Profile first. Web: `AVIF`/`WebP` `<picture>` + `srcset`/`sizes`, `decoding="async"`, `fetchpriority="high"` LCP only, `saveData`-aware decode, Brotli/Gzip + `Cache-Control`, `50ms` INP, no async waterfalls/barrel bloat. Systems/games: `16.67ms`/`8.33ms`, zero-alloc loops, batching/LOD/`KTX2`, bounded caches, no `N+1`.
4. **Security & privacy**: Validate boundaries; parameterized SQL, `shell=false`, anti-XSS (`CSP`), traversal guards; default-deny server auth & authoritative game state; `HttpOnly; Secure; SameSite` or Keychain; isolated WebView IPC; zero hardcoded secrets, PII-free logs.
5. **Architecture & minimal change**: Pure core isolated from adapters; state machines; single source of truth; smallest complete change & surgical diffs; typed errors (no empty `catch`); versioned idempotent schemas.
6. **Debugging, reliability & testing**: Root-cause first (3-fix stop rule); Red-Green-Refactor TDD; bounded timeouts, jittered retries, atomic writes (`temp -> fsync -> rename`); unit/integration/E2E checks; structured logs.
7. **Prose & comments**: Decision-first active prose, sentence-case headings, zero em/en dashes, emojis, or filler, verb-object CTAs, 1 to 2 line intent-only comments.

## Pre-Delivery Verification

1. Run fresh build, typecheck, linter, and tests after the final edit; verify exit codes and full output.
2. Check boundary validation, server auth, secret hygiene, and error redaction on backend/IPC/auth changes.
3. Verify real perf (media `currentSrc`, `Cache-Control`, bundles, or frame/RAM/query timings).
4. For relevant UI scope: `contrast_audit.py`, `vector_audit.py` before `@2x` PNGs, reflow, safe areas, Light/Dark, RTL, reduced motion, console.
5. Report only directly observed results, plus skipped checks or known risks in 1 to 2 lines.
