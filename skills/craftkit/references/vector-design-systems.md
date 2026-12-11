# Vector Design Systems Standard

Apply scope-matched vector canvas standards across UI design tools. Match output breadth strictly to the active scope tier before creating pages, components, or responsive frames.

## 1. Scope Tiers (Token & Output Discipline)

| Tier | Trigger Scope | Required Deliverables |
| :--- | :--- | :--- |
| **Tier S** | Single frame, component, state edit, or copy tweak | Edit or author ONLY the requested frame(s) or component(s) at the requested viewport (default Desktop `1440px`). Do NOT add Cover, UI Kit, extra viewports, unrequested flows, or Landing Page. |
| **Tier M** | Specific feature or multi-screen user flow | Author ONLY the requested flow screens and viewports. Reuse existing document styles/components; add one compact local token/component strip only when greenfield. |
| **Tier L** | Greenfield full product, full redesign, or full design system | Deliver up to 6 ordered pages below (omit Page `5` for internal tools or when not requested). |

### Tier L Canvas Architecture & Completeness

| Page Index & Name | Size | Required Contents |
| :--- | :--- | :--- |
| `0. Cover` | `1920x1080` | Brand mark, positioning, flow summary, viewport inventory, synthetic-data notice |
| `1. Design System & UI Kit` | 4 boards (`1440px` wide) | Native variable collection, Paint/Text styles, foundations, grids, master `component` states |
| `2. 01 - Desktop (1440px)` | `1440x900+` | Full shell (`240-260px` sidebar + fluid workspace, primary chart/table `>= 2/3` width) |
| `3. 02 - Tablet (834px)` | `834x1024+` | `56px` sticky bar + labeled `Menu` drawer toggle (+ open drawer state), `2x2` metrics, `>= 20px` clearance |
| `4. 03 - Mobile (390px)` | `390x844+` | Single-column (`16px` edge pad, `44px+` full-width CTAs, stacked key-value cards, drawer + `64-72px` bottom nav) |
| `5. 04 - Landing Page (Responsive)` | `1440/834/390px` (`sizingV: "hug"`) | Public funnel (`LP_01_Desktop_1440px`, `LP_02_Tablet_834px`, `LP_03_Mobile_390px`). Public products only. |

- **Reference grounding**: Benchmark 2 to 3 established reference products in the target domain for nav density, palette discipline, empty states, and trust cues.
- **Navigation coverage**: Build a screen for every visible nav item (zero dead links). Cover `Auth / Onboarding` and `Core Operational Workflows`; add `Users / RBAC`, `Audit Logs`, and `Settings` only when relevant to multi-role or enterprise products.
- **Landing sequence (Page `5` when public)**: Quiet `Navbar` (`Sign in`, trial CTA, Tablet/Mobile drawer trigger); Split or Scene `Hero` + live coded preview; `Ecosystem & Compliance Strip`; `Pain-to-Solution` + alternating `Workflow Showcases` (zero-text editorial art + domain artifacts); `Security & Team Strip`; `Pricing Tiers`; `FAQ`; `Closing CTA`; and `Footer` with synthetic-data notice.

## 2. Four UI Kit Boards (Tier L Only)

1. **Board 01 (Visual Foundations & Tokens)**: Geometric brand mark (zero UI emojis), WCAG 2.2 AA swatches (`>= 4.5:1` text, `>= 3.0:1` UI borders) for Brand, Canvas ramp, Inks, and Statuses (`Success`, `Warning`, `Danger`), type scale (`400`/`500`/`600` + `tnum`), and native Variables + Paint/Text styles.
2. **Board 02 (Spacing, Radii, Grids & Flow Map)**: `4px` spacing bar (`4, 8, 12, 16, 20, 24, 32, 48px`), nested radius (`innerRadius = max(4px, outerRadius - padding)`, e.g. Cards `12px` -> Inputs `8px` -> Badges `6px` -> Chips `4px`), 3-tier grids, and flow index.
3. **Board 03 (Master Components: Atoms & States)**: Reusable `component` masters for Buttons (`Primary`, `Secondary`, `Danger Outline`, `Hover`, `Disabled`, workflow-locked), Inputs (`Default`, `Focus`, `Error`, read-only / PII-masked), Status Pills, Role Badges, and geometric vector icons near `0,0`.
4. **Board 04 (Master Components: Shells, Overlays & States)**: Desktop sidebar, Tablet top bar, Mobile bottom nav (`44px+`), `<dialog>` confirm (`Cancel` focused), toasts, and `Empty`, `Loading`, and `Error` states.

## 3. Responsive Reflow Rules

Reflow layout per viewport tier rather than scaling Desktop frames proportionally:

| Pattern | Desktop (`1440px`) | Tablet (`834px`) | Mobile (`390px`) |
| :--- | :--- | :--- | :--- |
| **Primary Nav** | Fixed `240-260px` sidebar + workspace meta | `56px` sticky bar + labeled `Menu` drawer toggle | `56px` top bar + `64-72px` bottom nav (`44px+`) |
| **KPI Strip** | `3` to `4` cards in one row | `2x2` symmetric grid (`16px` gutter) | `2x2` compact grid or stacked cards |
| **Workbenches** | `2`-pane or `3`-pane horizontal split | Top 2-col or focus panel + stacked bottom panel | Vertical stack ordered by next action |
| **Data Tables** | `4` to `5` structured columns | Condensed `3` columns or secondary sublines | Stacked key-value cards (`min 12px`, `44px` row) |
| **Actions** | Inline button group (`36px` to `40px`) | `38px` to `42px` buttons (`>= 12px` gaps) | Full-width `44px+` CTA in thumb reach |

## 4. Token-Efficient Vector Execution & Layout Hygiene

1. **Reuse styles and component instances**: Bind tokens, Paint/Text styles, and master instances instead of duplicating raw primitives across screens.
2. **Explicit `fill: "none"` on wrappers**: Always set `fill: "none"` on structural auto-layout containers (rows, columns, headers, text stacks) so boxes never paint unintended `#FFFFFF` fills.
3. **Safe text sizing**: Pair `sizingH: "fill"` with `textAutoResize: "height"` on wrapping copy. Never put `sizingH: "fill"` wrapping text inside a `sizingH: "hug"` horizontal container; switch to a vertical stack or wrap inside a `fill` container. Reserve `widthAndHeight` hugging for short single-line badges and button labels.
4. **Narrow-breakpoint width budgeting**: Check chip strips and card headers against inner widths (`358px` Mobile inside `16px` padding, ~`250px` 3-col Tablet cards). Split chip bars into balanced rows (`2+2+1`) and shorten micro-labels so `clip` containers never crop text.
5. **Tabular numeric alignment**: Enable OpenType `tnum` on amounts, IDs, percentages, and metrics with generous column widths so monospace strings never truncate.
6. **Chunked batch execution**: Group mutations into deterministic batches of `<= 40` commands (`<= 45` combined per turn across distinct parent frames; never parallelize batches targeting the same vertical auto-layout parent; omit redundant defaults).

## 5. Audit-First Pre-Save QA Gate (Minimize Image Tokens)

1. Verify `0` missing font families via editor font inspection and check palette pairings with [contrast_audit.py](../scripts/contrast_audit.py).
2. Export the full document tree JSON (`pages[]` with nested `children`) and run [vector_audit.py](../scripts/vector_audit.py) FIRST (zero image tokens; pass `--expected-frames` in Tier L). Fix every issue until `0` overlaps, `0` zero-dim non-dividers, `0` copy defects (`\n`, em/en dashes, `\u2713`, emojis, raw tone enums, placeholders), `0` horizontal clips, and `0` parent-child overflows (`> 1.5px`).
3. Only AFTER `vector_audit.py` passes, export `@2x` PNGs and visually inspect ONLY newly created or modified frames. For tall scrollable frames (`>= 3000px`), slice top, middle, and bottom strips (pass a non-zero top offset like `y=1` if your slicer treats `0,0` as center-crop).
4. Save the native vector project file, export any requested interchange format, select the showcase page, and verify zero dirty state or leftover scratch documents remain.
