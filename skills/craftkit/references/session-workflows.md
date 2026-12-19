# Session workflows: design interrogation and handoff

Use these two workflows only when explicitly requested: interactive design interrogation sharpens ambiguous plans before coding, and session handoff transfers long-running context cleanly to a fresh session.

## 1. Interactive design interrogation (explicit request only)

Never impose questionnaires on normal greenfield builds; default CraftKit greenfield work uses the inline 5-line Brief from `SKILL.md`. Activate interrogation **only** when the user explicitly asks to be interviewed, grilled, or stress-tested on a plan, architecture, or decision.

- Read relevant repository context first so questions are grounded in real constraints, never generic checklists.
- Walk the decision tree one focused round at a time. Resolve dependencies in order so downstream questions build on settled answers.
- State a recommended default when one option clearly dominates, with concise tradeoffs.
- Probe edge cases, failure modes, data ownership, boundaries, rollback paths, and non-goals.
- Stop once every critical branch is settled. Summarize agreed decisions, open non-goals, and next steps before writing implementation code.

## 2. Long-session handoff

Activate when wrapping up a long conversation or transferring work to a fresh agent or session.

- Save the handoff markdown document to the OS temporary directory (`$TMPDIR`, fallback `/tmp`; `%TEMP%` on Windows), never inside the repository workspace unless requested.
- Start with the exact generation timestamp and an explicit staleness notice reminding the next agent to verify current branch, diff, PR, issue, and runtime state before acting.
- Reference existing specs, ADRs, commits, diffs, and artifacts by path or URL instead of pasting duplicate content.
- Redact all sensitive values: API keys, tokens, passwords, session cookies, and PII.
- Tailor emphasis to whatever focus the user specifies for the next session.

Recommended structure:

1. **Timestamp and staleness warning**
2. **Goal and current state** (what is done vs in progress, with concrete verification evidence)
3. **Key decisions settled** (brief rationale and rejected alternatives)
4. **Files touched and references** (paths, branches, commits, specs, diffs)
5. **Open risks, blockers, and next steps** (ordered, actionable)
6. **Suggested guides to load** (only the 1 to 2 relevant references or skills for the next session)
