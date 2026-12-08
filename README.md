# CraftKit

CraftKit is a multi-platform AI agent skill and plugin (`v1.4.0`) covering frontend UI engineering, structured visual audits, art direction, right-to-left (`rtl`) localization, purposeful motion, web performance and media optimization, WCAG 2.2 AA accessibility, fluid responsive layouts, direct technical writing, UI micro-copy, and intent-only code comments.

## What is included

- **Visual architecture, audits & art direction**: 4px spacing grids, WCAG-verified light/dark neutral palettes (`Cool Slate`, `Warm Stone`, `Deep Ink`), restrained typography and chart hierarchy, 8-layer polish audits, product-authentic hero visuals, and compositor-only animations.
- **Interactive resilience and product patterns**: Four required data states (`Populated`, `Empty`, `Loading`, `Error`), zero dead controls, Light/Dark/System theme parity, `<dialog>` confirmation guardrails, decision-focused executive dashboards, multi-portal privacy boundaries, multi-format exports/imports, metered unit-cost calculators, and curated knowledge hubs.
- **Accessibility, RTL & verified contrast**: Semantic HTML defaults, keyboard and focus contracts, WCAG 2.2.2 Pause/Play carousel controls, RTL logical properties and bidirectional text isolation, and a zero-dependency Python hex contrast auditor.
- **Fluid responsive layouts, web performance, and zero-stall media**: Phone, tablet, and desktop breakpoint adaptation, single-source `<main>` shell clearance (`>= 20px` below compact sticky headers), `>= 44x44px` touch targets, `AVIF`/`WebP` `<picture>` negotiation with responsive `srcset`/`sizes`, simultaneous stacked media crossfades backed by idle `img.decode()` warming, HTTP cache headers with Brotli/Gzip compression, and `50ms` INP task budgeting.
- **Writing and code comment hygiene**: Conclusion-first active prose, verb-object UI micro-copy, generic filler removal, zero decorative emojis or em/en dashes, and concise comments explaining non-obvious business invariants, security checks, or edge cases.

## Reference modules

Consult [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) first, then open only the reference file matching the active task:

| Reference | Scope | When to read |
| :--- | :--- | :--- |
| [design-tokens.md](skills/craftkit/references/design-tokens.md) | 4px spacing scale, `Cool Slate`/`Warm Stone`/`Deep Ink` ramps, nav density, typeface pairings, nested radii, duration tokens | Setting or auditing visual tokens and shell density |
| [visual-audit.md](skills/craftkit/references/visual-audit.md) | 3-tier audit triage, 8-layer polish sequence, chart & stat-card hierarchy, product substitution check | Reviewing existing UI or polishing generic templates |
| [visual-media.md](skills/craftkit/references/visual-media.md) | Scene vs split heroes, coded product previews, consent-gated generation prompts, surface blending, lightweight canvas effects | Planning hero scenes, empty states, or custom artwork |
| [motion-and-animation.md](skills/craftkit/references/motion-and-animation.md) | Public vs admin pacing tiers, compositor properties, image/carousel transitions, scroll reveals, `@starting-style` dialogs, reduced motion | Designing or auditing page, panel, media, dialog, toast, or scroll animations |
| [product-patterns.md](skills/craftkit/references/product-patterns.md) | Executive KPIs, portal separation, confirmation dialogs, `.xlsx`/`.pdf`/`.csv` exports, living glossaries, calculators, theme parity | Building multi-role web apps, admin tools, or customer/member portals |
| [accessibility-wcag.md](skills/craftkit/references/accessibility-wcag.md) | WCAG 2.2 AA contrast thresholds, native semantics, keyboard contracts, focus management, document landmarks | Reviewing contrast, dialogs, drawers, tabs, forms, or heading hierarchy |
| [rtl-and-i18n.md](skills/craftkit/references/rtl-and-i18n.md) | Logical CSS properties, selective icon mirroring, `<bdi>` isolation, consistent numeral systems, Arabic/Hebrew/Persian typography | Building or auditing right-to-left (`rtl`) or mixed bidirectional scripts |
| [responsive-and-cwv.md](skills/craftkit/references/responsive-and-cwv.md) | Compact/medium/wide layout adaptation, shared shell clearance, touch sizing, media aspect locking, LCP/CLS/INP checks | Building multi-breakpoint layouts or diagnosing reflow and layout shift |
| [performance-optimization.md](skills/craftkit/references/performance-optimization.md) | `AVIF`/`WebP` `<picture>` delivery, responsive `srcset`, simultaneous stacked crossfades, idle `img.decode()` warming, `content-visibility`, HTTP cache headers | Optimizing slow image swaps, large asset payloads, INP lag, or asset caching |
| [writing-and-copy.md](skills/craftkit/references/writing-and-copy.md) | Direct prose rules, sentence-case headings, UI button/state/error micro-copy, generic filler removal | Drafting or editing documentation, PRs, commit messages, or interface strings |
| [code-comments.md](skills/craftkit/references/code-comments.md) | Signal-only commenting rules, patterns to remove vs keep, refactoring examples | Reviewing or cleaning source code comments across modules |

## How CraftKit works

1. **Always-on router**: [rules/AGENTS.md](rules/AGENTS.md) activates standards only within their domain boundaries (UI craft, technical prose, or code comments) and never overrides repository architecture, security policy, CLI conventions, or backend specs.
2. **Progressive disclosure**: [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) holds the core workflow and reads repository `DESIGN.md` tokens first before loading individual manuals from `skills/craftkit/references/`.
3. **5-line Product Design Brief**: For greenfield UI without an existing spec, define Purpose, Character, Domain context & palette, Focus moment, and Signature detail inline without stalling behind user questionnaires.
4. **Pre-delivery QA**: Before closing a task, run project build/typecheck commands, audit custom color pairs via `contrast_audit.py`, check phone (`375px` to `390px`), tablet (`768px` to `820px`), and desktop (`1440px`) viewports for zero overflow, test dialogs, Light/Dark parity, RTL isolation if applicable, `prefers-reduced-motion: reduce`, and product distinctiveness.

## Repository structure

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
│       │   ├── accessibility-wcag.md      # WCAG 2.2 AA & keyboard contracts
│       │   ├── code-comments.md           # Signal-only comment rules
│       │   ├── design-tokens.md           # Spacing, color ramps, type, radii, motion tokens
│       │   ├── motion-and-animation.md    # Motion tiers, media swaps, dialogs, reduced motion
│       │   ├── performance-optimization.md # AVIF/WebP media, pre-decode, caching, INP
│       │   ├── product-patterns.md        # Dashboards, portals, confirmations, exports
│       │   ├── responsive-and-cwv.md      # Breakpoints, clearance, touch targets, CWV
│       │   ├── rtl-and-i18n.md            # RTL mirroring, bidi isolation, script typography
│       │   ├── visual-audit.md            # 3-tier audit triage, 8-layer polish, chart hierarchy
│       │   ├── visual-media.md            # Art direction, prompt structure, blending, canvas
│       │   └── writing-and-copy.md        # Prose & UI micro-copy craft
│       └── scripts/
│           ├── contrast_audit.py          # WCAG 2.x hex contrast checker
│           └── skill_lint.py              # Manifest, link, and hygiene linter
├── CHANGELOG.md                           # Version history and release notes
├── CONTRIBUTING.md                        # Authoring and verification guidelines
├── LICENSE
├── README.md
└── plugin.json                            # Antigravity plugin manifest
```

## Installation and updates

### Antigravity

Install directly from GitHub:

```bash
agy plugin install https://github.com/rivaldigunawanyusuf/craftkit
```

Or clone directly into your Antigravity plugins folder (`~/.gemini/config/plugins/craftkit`) and run `git pull --ff-only origin main` to update later.

### Agent Skills CLI (Claude Code, Codex, Cursor, and compatible tools)

```bash
npx skills add rivaldigunawanyusuf/craftkit
```

### Manual project or global install

Copy [skills/craftkit/SKILL.md](skills/craftkit/SKILL.md) alongside its `references/` and `scripts/` directories into `.agents/skills/craftkit/` inside your project or your global agent skills directory. Include [rules/AGENTS.md](rules/AGENTS.md) if your environment loads workspace rule files so standards activate automatically.

To update a manual clone, pull `main` cleanly (`git pull --ff-only origin main`) and re-run `skill_lint.py`.

## Bundled scripts

Both utilities run on the Python 3 standard library with zero third-party packages.

### Contrast checker

Audit one or more hex color pairs against WCAG thresholds (`--level aa|aa-large|ui|aaa|aaa-large`) with optional JSON output:

```bash
python3 skills/craftkit/scripts/contrast_audit.py "#52525b" "#fafafa"
python3 skills/craftkit/scripts/contrast_audit.py --pair "#18181b:#ffffff" --pair "#71717a:#18181b" --level ui
python3 skills/craftkit/scripts/contrast_audit.py "#1d4ed8" "#ffffff" --json
```

Exit codes: `0` when every pair passes, `1` when any pair fails, and `2` on invalid input or arguments.

### Repository linter

Validate JSON manifests, version parity between `plugin.json` and `.claude-plugin/plugin.json`, `SKILL.md` frontmatter, internal markdown links across root and skill files, local machine paths, and punctuation rules:

```bash
python3 skills/craftkit/scripts/skill_lint.py
python3 skills/craftkit/scripts/skill_lint.py --root path/to/craftkit
```

Exit codes: `0` when all checks pass and `1` if any validation error is found.

## Changelog, contributing, and license

Review [CHANGELOG.md](CHANGELOG.md) for release notes, [CONTRIBUTING.md](CONTRIBUTING.md) for authoring conventions and pre-commit checks, and [LICENSE](LICENSE) for MIT licensing terms.
