# Contributing to CraftKit

Keep every rule, example, and script portable across teams and codebases.

## Content and hygiene rules

- **Domain-agnostic guidance only**: Never reference client names, proprietary projects, internal URLs, specific regional deployments, or private infrastructure. Express every pattern in reusable engineering terms.
- **No local machine paths**: Never commit absolute home directory paths in documentation, code snippets, or script examples.
- **Typography and tone**: Write direct, active sentences with plain sentence-case headings. Do not use em dashes, en dashes, spaced double hyphens, or decorative emojis in prose.
- **Third-party clean-room boundary**: Do not copy third-party files, proprietary screenshots, or external prompt dumps into this repository.

## Where changes belong

- **[rules/AGENTS.md](rules/AGENTS.md)**: Keep concise (`<= 45` lines). Summarize high-signal always-on triggers and point to `SKILL.md` for details.
- **[skills/craftkit/SKILL.md](skills/craftkit/SKILL.md)**: Maintain the 7 pillars, domain routing table, design workflow, and verification checklist without exceeding focused summary length.
- **[skills/craftkit/references/](skills/craftkit/references/design-tokens.md)**: Place detailed tokens, CSS patterns, product matrices, and examples inside focused topic guides rather than inflating `SKILL.md`.
- **[plugin.json](plugin.json) & [.claude-plugin/plugin.json](.claude-plugin/plugin.json)**: Keep both plugin manifests synchronized on the exact same semantic `version` whenever releasing changes, and record user-facing additions in [CHANGELOG.md](CHANGELOG.md).

## Verification before pushing

Run both Python 3 utilities from the repository root and confirm zero warnings or failures:

```bash
python3 skills/craftkit/scripts/skill_lint.py
python3 skills/craftkit/scripts/contrast_audit.py "#52525b" "#fafafa"
```

When adding or renaming reference files under `skills/craftkit/references/`, update the structure tree and reference table in [README.md](README.md) as well as links inside [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md).
