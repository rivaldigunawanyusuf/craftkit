# CraftKit Always-On Standards

## Scope Boundary

CraftKit governs UI engineering craft, accessibility, responsive layout behavior, technical prose, UI micro-copy, and code comment hygiene. It never overrides repository architecture, security policies, CLI workflows, or backend specifications.

## Context Triggers

1. **UI, component, styling, and layout work**:
   - Read [skills/craftkit/SKILL.md](../skills/craftkit/SKILL.md) before writing or refactoring screens.
   - Apply all standards inline while building: honest 3-tier audit triage, quiet chrome with focused domain visuals and clean chart hierarchy, Light/Dark/System theme parity, confirmation dialogs before consequential actions, decision-focused dashboards and tabbed workspaces, multi-format exports where appropriate, purposeful GPU-composited motion with zero-stall stacked image crossfades, idle/intent pre-decoding, modern AVIF/WebP delivery, HTTP asset caching, and reduced-motion parity, logical properties for RTL layouts when present, and single-source shell clearance across mobile, tablet, and desktop. Respect existing `DESIGN.md` or design-system tokens in the repository first.
   - Never stall normal implementation with mode questionnaires. Ask at most one targeted question only if greenfield product direction is genuinely unclear.

2. **Prose, documentation, commit messages, PR descriptions, and UI strings**:
   - Lead with the decision or fact, use active voice and concrete verbs, and keep headings in plain sentence case.
   - Avoid filler openers, theatrical closers, inflated adjectives, and buzzwords.
   - Prefer commas, periods, colons, or parentheses instead of em or en dashes in prose and UI text. Avoid decorative emojis in technical copy and interfaces.

3. **Code editing and code reviews**:
   - Keep comments concise (1 to 2 lines, sentence case) and focused strictly on non-obvious intent: business rules, security invariants, concurrency or protocol edge cases, performance tradeoffs, and external workarounds.
   - Never emit section banners, step-by-step narration, or comments that restate what the code already shows.
   - Never alter executable logic when cleaning or tightening comments.
