# Two-axis code review

Review changes since a fixed git reference along two independent axes so style conformance never hides wrong behavior and spec fulfillment never hides structural defects. Pair with [visual-audit.md](visual-audit.md) for rendered UI reviews and [security-and-privacy.md](security-and-privacy.md) for deep security audits.

## 1. Pin scope and gather inputs

1. Resolve the fixed reference requested by the user (commit, branch, tag, merge-base, or `HEAD~N`). Ask if none is given.
2. Verify the ref resolves (`git rev-parse <ref>`) and the diff is non-empty before deeper analysis:
   - Diff: `git diff --merge-base <ref>`
   - Untracked files: `git ls-files --others --exclude-standard`
   - Commits: `git log <ref>..HEAD --oneline`
3. **Spec sources** (in order): issue references in commit messages, user-provided path, matching file under `docs/` or `specs/`. If none exists, ask once or mark the Spec axis as "no spec available".
4. **Standards sources**: repository guides (`CODING_STANDARDS.md`, `CONTRIBUTING.md`, architecture docs, `AGENTS.md`, linter configs). Skip checks already enforced automatically by configured linters or formatters.

## 2. Two independent axes

Evaluate each axis separately (in parallel fresh sub-agents when available so findings do not bleed across axes):

### Standards axis

- Cite every hard violation of a documented repository standard with file path and rule.
- Check the 12 classic refactoring smells below as **labelled judgement calls** (a documented repository standard always overrides a smell):
  - **Mysterious Name**: identifier hides what it holds or does. Rename or clarify design.
  - **Duplicated Code**: same logic shape appears in multiple hunks/files. Extract shared helper.
  - **Feature Envy**: method reads another object's data more than its own. Move closer to that data.
  - **Data Clumps**: same fields/params travel together repeatedly. Group into one cohesive type.
  - **Primitive Obsession**: raw string/number standing in for a domain concept. Wrap in a small type or enum.
  - **Repeated Switches**: identical conditional dispatch recurs across files. Use a shared map or polymorphism.
  - **Shotgun Surgery**: one logical change scatters edits across many files. Colocate related logic.
  - **Divergent Change**: one file changes for several unrelated reasons. Split by responsibility.
  - **Speculative Generality**: unused abstractions, options, or hooks. Delete and inline until needed.
  - **Message Chains**: deep `a.b().c().d()` traversal coupling callers. Hide behind one helper method.
  - **Middle Man**: thin wrapper that only delegates onward. Call the real target directly.
  - **Refused Bequest**: subclass ignores most inherited behavior. Prefer composition.

### Spec axis

Quote the originating spec line for each finding:

- Missing or partially implemented requirements.
- Unrequested behavior or scope creep beyond the spec.
- Implemented behavior that mismatches what the spec actually requires.

## 3. Output format

- Report under separate `## Standards` and `## Spec` headings.
- Quote concrete hunks and cite file paths/lines.
- Do **not** merge, interleave, or cross-rank findings between the two axes.
- End with a one-line summary giving total findings per axis and the highest-impact item within each axis separately (if any).
