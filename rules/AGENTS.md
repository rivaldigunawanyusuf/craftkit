# CraftKit Standards

Scope: web, mobile, desktop, games, 2D/3D, APIs, CLIs. Never overrides repo architecture, security policies, or user specs.

## Scope & Token Rules (L0 -> L1 -> L2)
- **No unsolicited enhancements**: On bugfixes, small updates, or API/logic edits, change ONLY what was asked; skip `SKILL.md` and never add unrequested animations, UI redesigns, or unrelated refactors. Apply only the touched layer's safety floor.
- **Craft mode**: Open [SKILL.md](../skills/craftkit/SKILL.md) + 1 to 2 `references/` ONLY for new builds/screens/scenes, audits, perf/security passes, or explicit enhancement requests.

## Core Invariants (Touched Domain Only)
- **Visual & UX**: Quiet chrome or game value hierarchy; 4px grid; WCAG AA (`4.5:1`/`3:1`); Light/Dark/System; `Populated`/`Empty`/`Loading`/`Error`; `<dialog>` confirms; GPU motion, stacked crossfades, `prefers-reduced-motion`; safe areas, RTL/CLI/gamepad norms, zero overflow.
- **Performance**: Measure first; no invented metrics. Web: `AVIF`/`WebP` `<picture>` + `srcset`/`sizes`, `img.decode()`, HTTP cache, `50ms` INP. Systems/games: `16.67ms`/`8.33ms` frames, zero-alloc loops, bounded caches, workers, no `N+1`.
- **Security & Architecture**: Validate boundaries; default-deny server auth; parameterized SQL, no XSS/traversal/unsafe IPC; no secrets/PII logs. Pure core logic, explicit states, YAGNI, timeouts/atomic saves, verify builds/tests last.
- **Prose & Comments**: Direct prose, sentence-case headings, no em/en dashes, emojis, or filler. Comments: 1 to 2 lines for non-obvious intent only; no banners or narration.
