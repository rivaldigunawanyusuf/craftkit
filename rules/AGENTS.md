# CraftKit Standards

Applies to web, mobile, desktop, games, 2D/3D, APIs, and CLIs. Never overrides repo architecture, security policies, or user specs.

## Token Budget (L0 -> L1 -> L2)
- Routine fixes, single-file tweaks, copy, or CRUD: apply invariants below directly; skip `SKILL.md`.
- New screens/scenes, audits, perf/security passes, or multi-file design: read [SKILL.md](../skills/craftkit/SKILL.md), then load at most 1 to 2 matching `references/` files.

## Core Invariants
- **Visual & UX**: Quiet chrome or clear game value hierarchy; 4px grid; WCAG AA contrast (`4.5:1` text, `3:1` UI); Light/Dark/System; `Populated`/`Empty`/`Loading`/`Error`; `<dialog>` confirms; GPU-only motion, stacked crossfades, `prefers-reduced-motion`; safe areas, keyboard/gamepad/RTL/CLI norms, zero overflow.
- **Performance**: Measure first; never invent timings. Web: `AVIF`/`WebP` `<picture>` + `srcset`/`sizes`, `img.decode()` warmup, HTTP cache, `50ms` INP. Apps/games/APIs: `16.67ms`/`8.33ms` frames, zero-alloc loops, bounded caches, workers, no `N+1`.
- **Security & Architecture**: Validate boundaries; default-deny server auth; parameterized SQL, no XSS/traversal/unsafe IPC; zero secrets or PII logs. Isolate pure core logic, explicit states, YAGNI, timeouts/atomic saves, verify builds/tests last.
- **Prose & Comments**: Direct active prose, sentence-case headings, zero em/en dashes, emojis, or filler. Comments: 1 to 2 lines for non-obvious intent only; zero banners or narration.
