# CraftKit Always-On Standards

## Scope Boundary

CraftKit governs cross-domain software engineering craft across web, mobile, desktop, games, interactive 2D/3D works, APIs, and CLIs. It never overrides repository architecture decisions, security policies, CLI conventions, or explicit user specifications.

## Context Triggers

1. **Visual design, UI, apps, games, and interactive/artistic software**:
   - Read [skills/craftkit/SKILL.md](../skills/craftkit/SKILL.md) before writing or refactoring screens, scenes, or UI shells.
   - Apply standards inline: honest audit triage, quiet UI chrome or clear foreground-to-background game/artistic value hierarchy, focused domain visuals, Light/Dark/System parity, accessible `<dialog>` confirmations, decision-focused dashboards and complete `Populated`/`Empty`/`Loading`/`Error` states, GPU-composited motion with zero-stall stacked crossfades and `prefers-reduced-motion` parity, platform safe areas/keyboard/gamepad/CLI conventions, RTL logical properties when present, and single-source overflow-free layouts.
   - Never stall implementation behind questionnaires; ask at most one targeted question only if product direction is unclear.

2. **Performance across web, mobile, desktop, games, and backend services**:
   - Deliver modern `AVIF`/`WebP` media with responsive `srcset`/`sizes`, idle/`img.decode()` warming, and HTTP caching on web, paired with profiled `16.67ms`/`8.33ms` frame budgets, allocation-clean hot loops, bounded caches, worker offloading, and `N+1`-free queries across systems. Never claim unmeasured timings.

3. **Security, software architecture, reliability, and testing**:
   - Validate all trust boundaries strictly, enforce default-deny server/authoritative checks, prevent SQL/command/XSS/path injection, isolate webview IPC, and keep zero hardcoded secrets or leaked PII.
   - Separate pure core logic from frameworks, model lifecycles explicitly, apply YAGNI, guard timeouts/retries/atomic saves cleanly, and verify tests/builds after the final edit.

4. **Prose, documentation, commit messages, PR descriptions, and UI strings**:
   - Lead with the decision or fact, use active voice, plain sentence-case headings, and standard punctuation (commas, periods, colons, parentheses; zero em/en dashes, decorative emojis, or filler hype).

5. **Code editing and code reviews**:
   - Keep comments concise (1 to 2 lines, sentence case) focused strictly on non-obvious intent (business rules, security invariants, concurrency edge cases, performance tradeoffs, workarounds) with zero section banners or obvious narration.
