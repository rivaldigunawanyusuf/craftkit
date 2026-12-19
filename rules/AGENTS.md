# CraftKit Scope Gate

CraftKit never overrides repo architecture, security rules, CLI conventions, or explicit user instructions.

## 1. Small Tasks (Default: Surgical, Skip Full Load)
- For narrow edits, copy/config tweaks, or simple Q&A, skip `SKILL.md` and `references/`.
- Edit only requested lines; reuse repo helpers/stdlib; zero unrequested UI, motion, abstractions, or refactors.
- Surface assumptions; never skip boundary validation, security, data safety, or relevant checks.
- On bugs/failures, inspect root cause and callers before patching; verify claims with fresh command output.

## 2. Demand-Driven Mode (Load Targeted Only)
- Open [SKILL.md](../skills/craftkit/SKILL.md), then load at most 1 to 2 matching `references/` guides for:
  - New projects, features, screens, scenes, audits, redesigns, or optimization asks.
  - Complex bugs/TDD, two-axis git reviews, SSR/component perf, design interrogation, or session handoffs.
  - Vector UI design (match scope tier; verify with `vector_audit.py` before PNGs).
