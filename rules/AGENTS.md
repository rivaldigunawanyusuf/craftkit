# CraftKit Scope Gate

CraftKit never overrides repo architecture, security policies, CLI conventions, or explicit user instructions.

## 1. Small Tasks & Maintenance (Default: Do Not Activate CraftKit)
- For bugfixes, narrow edits, API/logic tweaks, copy fixes, config edits, or minor updates to existing working code:
  - Stay strictly surgical: edit only the requested lines/files and skip reading `SKILL.md` or `references/`.
  - Never add unrequested UI restyling, animations, dialogs, image pipelines, or unrelated refactors.
  - Keep basic hygiene only on lines you write: validate inputs/auth on touched backend boundaries, zero hardcoded secrets, clean prose (no em/en dashes or emojis), concise intent-only comments, and run relevant checks.

## 2. Craft Mode (Only for New Projects, New Features, or Explicit Requests)
- Activate CraftKit automatically ONLY when starting a new project, building a new feature/screen/page/scene from scratch, auditing a system, or when asked to redesign, animate, optimize, or polish.
- Open [SKILL.md](../skills/craftkit/SKILL.md), then load at most 1 to 2 `references/` guides matching the requested domain.
