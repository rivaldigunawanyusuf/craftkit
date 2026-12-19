# Minimal change and surgical editing

Deliver the smallest complete change that fully solves the request without speculation, unrelated edits, or hidden assumptions. Pair this guide with [software-architecture.md](software-architecture.md) for structural design and [debugging-and-tdd.md](debugging-and-tdd.md) for bugs and tests.

## 1. Before editing

- Read the task and every file it directly touches. Trace affected callers, tests, fixtures, config, and exports so nothing breaks downstream.
- Check blast radius: data exposure or loss, contract breaks, and existing callers that may stop working. That defines scope; unrequested features do not.
- Surface assumptions explicitly. When multiple reasonable interpretations exist or requirements conflict, stop and present the options briefly instead of guessing silently.
- If a significantly simpler approach solves the same problem, state it before building.

## 2. Smallest complete change ladder

Pick the first option that completely solves the task:

1. **Need to exist?** Drop unrequested features, options, and "for later" flexibility; mention them in one line if relevant. A vague request gets the smallest working core.
2. **Already in this repository?** Reuse existing helpers, components, services, and conventions the way surrounding code does.
3. **Standard library or platform feature?** Prefer built-in capabilities unless the repository has its own standard helper.
4. **Already-installed dependency?** Reuse it. Never add a new package for a few lines of logic.
5. **Clear one-liner?** Write it only when a reader grasps it at a glance (a cryptic one-liner is not simple).
6. **Otherwise**: Write the minimum clean code that solves the problem completely.

## 3. Surgical diff discipline

- Every changed line must trace directly to the request. Never restyle, reformat, or "improve" unrelated adjacent code, comments, or working modules.
- Match repository style and existing layers, even if you would organize differently from scratch.
- Remove imports, variables, and helpers made unused by your own change. Flag pre-existing dead code instead of deleting it unasked.
- Deletion beats addition. Prefer shallow, direct logic over premature wrappers, base classes, single-use abstractions, or unneeded type conversions.
- Preserve error handling and validation when moving or merging code.
- On equal-sized solutions, choose the one that handles edge cases correctly.
- Mark deliberate deferred limits with a single concise comment: `shortcut: <the limit>, <when to upgrade>`.
- Non-trivial new logic (branches, loops, parsers, money, security, or new scripts) leaves one focused test or self-check; trivial edits need none.

## 4. Non-negotiable floor

Never trim:

- Input validation at trust boundaries.
- Error handling that prevents data loss or corruption.
- Security and authorization checks.
- Accessibility requirements in UI scope.
- Real hardware calibration or runtime safety constraints.
- Explicit requirements requested by the user.

## 5. Operating intensity and close-out

- **Standard (default)**: Apply all rules above automatically on coding tasks.
- **Advisory**: When the user asks for options first, implement what was requested and note the smaller alternative in one line.
- **Strict pushback**: When the user asks to challenge scope aggressively, question every part the core need does not justify before writing code.
- Close replies with 1 to 2 short lines covering anything intentionally skipped or unchecked, plus any risk the user should know.
