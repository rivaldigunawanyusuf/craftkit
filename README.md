# CraftKit

CraftKit is a multi-platform AI agent skill and plugin covering UI engineering craft, WCAG 2.2 AA accessibility, fluid responsive layouts, Core Web Vitals performance, direct technical writing, UI micro-copy, and signal-only code comments.

## What Is Included

- **Visual architecture**: 4px spacing scale, pre-verified light/dark neutral palettes (`Cool Slate` and `Warm Stone`), typography hierarchy rules, concentric radii, and reduced-motion-safe transitions.
- **Interactive resilience & product patterns**: Four required data states (`Populated`, `Empty`, `Loading`, `Error`), zero dead controls, Light/Dark/System theme parity, confirmation guardrails, executive dashboards, multi-portal privacy boundaries, data exports, and curated knowledge hubs.
- **Accessibility & contrast verification**: Semantic HTML defaults, keyboard contracts, and a standalone Python contrast checker.
- **Fluid layout & performance**: Phone/tablet/desktop reflow rules, touch target sizing, zero horizontal overflow, and LCP/CLS/INP safeguards.
- **Writing & code hygiene**: Direct prose standards, action-oriented UI micro-copy, and intent-only code comment rules.

## Repository Structure

```text
craftkit/
├── .claude-plugin/
│   └── plugin.json                        # Claude Code plugin manifest
├── assets/
│   └── logo.svg                           # Plugin emblem
├── rules/
│   └── AGENTS.md                          # Always-on rule router
├── skills/
│   └── craftkit/
│       ├── SKILL.md                       # Primary skill specification
│       ├── references/
│       │   ├── accessibility-wcag.md
│       │   ├── code-comments.md
│       │   ├── design-tokens.md
│       │   ├── motion-and-animation.md
│       │   ├── product-patterns.md
│       │   ├── responsive-and-cwv.md
│       │   └── writing-and-copy.md
│       └── scripts/
│           ├── contrast_audit.py          # WCAG 2.x hex contrast checker
│           └── skill_lint.py              # Manifest, link, and hygiene linter
├── LICENSE
├── README.md
└── plugin.json                            # Antigravity plugin manifest
```

## Installation

### Antigravity

Install directly from GitHub:

```bash
agy plugin install https://github.com/rivaldigunawanyusuf/craftkit
```

Or clone into your Antigravity plugins directory (`~/.gemini/config/plugins/craftkit`).

### Agent Skills CLI (Claude Code, Codex, Cursor, and compatible tools)

```bash
npx skills add rivaldigunawanyusuf/craftkit
```

### Manual Project or Global Install

Copy [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) and its sibling `references/` and `scripts/` folders into `.agents/skills/craftkit/` inside a repository, or into your agent's global skills folder.

If your environment also loads project rules, include [rules/AGENTS.md](rules/AGENTS.md) so the standards activate automatically across UI, prose, and code tasks.

## Bundled Scripts

Both utilities use the Python 3 standard library and require no external dependencies.

### Contrast Checker

Audit one or more foreground/background hex pairs against WCAG thresholds:

```bash
python3 skills/craftkit/scripts/contrast_audit.py "#52525b" "#fafafa"
python3 skills/craftkit/scripts/contrast_audit.py --pair "#18181b:#ffffff" --pair "#71717a:#18181b" --level ui
python3 skills/craftkit/scripts/contrast_audit.py "#1d4ed8" "#ffffff" --json
```

### Repository Linter

Verify plugin manifests, `SKILL.md` frontmatter, relative markdown links, and hygiene rules:

```bash
python3 skills/craftkit/scripts/skill_lint.py
```

## License

Released under the [MIT License](LICENSE).
