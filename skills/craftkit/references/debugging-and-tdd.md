# Root-cause debugging, TDD, and verification

Eliminate guessing during debugging, prove behavior changes with failing-first tests, and verify every completion claim with fresh command output. Pair with [minimal-change.md](minimal-change.md) for scoped fixes and [reliability-and-testing.md](reliability-and-testing.md) for broader test strategy and observability.

## 1. Core gates

- **Root cause first**: No production fix before completing root-cause investigation. Symptom patches are rework.
- **Failing test first**: For new logic, behavior changes, or bugfixes, write and observe a failing test before writing production code (skip only for trivial copy/config changes or throwaway prototypes).
- **Fresh evidence always**: Never claim work is complete, fixed, passing, or clean without running the proving command after the final edit and reading its full output and exit code.

## 2. Four-phase root-cause debugging

Complete each phase before moving to the next, especially under time pressure or after a failed patch:

1. **Investigate root cause**:
   - Read complete error messages, warnings, stack traces, line numbers, and error codes.
   - Reproduce reliably with exact steps. If non-reproducible, gather more evidence instead of guessing.
   - Check recent changes (`git diff`, recent commits, dependency or config updates, environment differences).
   - In multi-layer pipelines (API -> service -> DB, CI -> build -> package), instrument component boundaries to log inputs, outputs, and config propagation once so evidence pinpoints the failing layer.
   - Trace bad values backward through the call stack to where they originate; fix at the source.
2. **Compare patterns**: Find a working sibling implementation in the same repository and list every relevant difference (assumptions, types, dependencies, execution order, environment).
3. **Test one hypothesis**: State one falsifiable hypothesis ("X fails because Y"). Make the smallest single-variable test change to confirm or disprove it. Do not bundle speculative edits.
4. **Fix at the source**:
   - Grep every caller of the shared function before editing.
   - Write a minimal failing regression test reproducing the exact symptom, fix the root cause once, and re-run the suite.
   - **Three-fix stop rule**: If three attempted fixes fail or reveal new breakage elsewhere, stop patching. Step back, question the underlying architecture or assumptions, and discuss options with the user.

## 3. Red-green-refactor cycle

1. **Red**: Write one minimal test for one behavior with a clear name, exercising real code (avoid mocks unless an external seam cannot be exercised).
2. **Verify red**: Run the test command and confirm it fails because the behavior is missing or broken, not because of a syntax or setup error.
3. **Green**: Write the smallest implementation that makes the test pass. Do not add speculative options.
4. **Verify green**: Re-run the relevant test suite and confirm zero failures or unintended regressions.
5. **Refactor**: Clean up duplication or naming only while tests stay green, then re-run once.
- When writing a regression test after an exploratory repro, verify it fails without the fix (revert or stash temporarily) and passes with the fix restored.

## 4. Pre-completion verification gate

Before stating completion or satisfaction, committing, or opening a PR:

1. **Identify** the exact command that proves the claim (`test`, `build`, `typecheck`, `lint`, or repro command).
2. **Run** it fresh in full (no partial slices or stale cached runs).
3. **Read** the complete output, exit code, failure counts, and skipped tests.
4. **Report** only directly observed results. Avoid hedging words ("should", "probably", "seems to", "looks correct").

| Claim | Required evidence | Insufficient evidence |
| :--- | :--- | :--- |
| Tests pass | Fresh test output with 0 failures | Previous run, mental trace |
| Lint clean | Fresh linter output with 0 errors | Partial file check |
| Build succeeds | Build command exit 0 | Linter or typecheck alone |
| Bug fixed | Original symptom re-run and passing | Code changed without repro |
| Sub-task complete | Actual VCS diff and independent check | Sub-agent self-report alone |
| Requirements met | Line-by-line check against request/spec | Tests passing alone |
