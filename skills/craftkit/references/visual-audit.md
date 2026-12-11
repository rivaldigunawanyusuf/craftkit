# Design Audit & Structured Polish Sequence

Audit existing interfaces honestly, preserve deliberate brand craft, and resolve layout, contrast, copy, and visual clutter in a predictable sequence. Keep structural chrome quiet so attention concentrates on one or two genuine product moments rather than competing decorative effects.

## 1. Three-Tier Audit Triage

Inspect the live rendered screen (or full HTML/component output) alongside source files before editing:

- **Full structural overhaul**: Systemic failures across spacing rhythm, color discipline, typography, iconography, and copy quality. Execute all eight polish passes in order while retaining the core product purpose, real features, and section sequence.
- **Targeted polish**: Coherent existing brand and visual structure with localized flaws. Preserve the established palette, typefaces, layout geometry, and custom artwork; fix only confirmed defects and list optional larger enhancements separately in the summary report.
- **Already sound**: Well-proportioned, accessible, and distinct interface. Report that no overhaul is needed, suggest at most 2 to 3 measured parameter adjustments, and stop unless the user approves changes.

For right-to-left (`ar`, `fa`, `ur`, `he`) or CJK (`ko`, `ja`, `zh`) locales, apply [rtl-and-i18n.md](rtl-and-i18n.md) before running the layout and typography passes.

### Liveliness Dials & Owner-Direction Protocol

- **Avoid sterile defaults**: Stripping visual clutter without positive direction yields a flat white/grey void (`1px` grey borders, default fonts, zero identity). Set three explicit dials (`1` Calm, `2` Balanced, `3` Bold) from `DESIGN.md` or the product brief and hold them across the whole interface: `ENERGY` (visual presence), `RHYTHM` (section and card composition variety), and `MOTION` (hover-only vs transitions/reveals vs choreographed motion). If no direction exists and the user cannot clarify, keep dials at `1 / 1 / 1` and label the output a draft without direction.
- **Direction-vs-rule conflicts**: When `DESIGN.md` or an owner brief explicitly requests a discouraged effect (such as glow, glass surfaces, or dense card grids), do not silently obey or silently override it: name the element and conflicting rule briefly and ask whether to keep or drop it. Never challenge legitimate brand identity such as a bold palette or unusual typeface.

---

## 2. Ordered Eight-Layer Polish Sequence

Apply fixes in this sequence across the active view before moving to the next layer. Adjusting spacing before typography and visuals prevents wasted rework:

1. **Spacing & alignment**:
   - Align every margin, padding, gap, and fixed height to the `4px` base scale (keep `2px` micro-adjustments only inside tight controls or exact optical centering). Replace odd values such as `mt-[13px]` or `h-[31px]`.
   - Enforce equal height, padding, and gaps across sibling list rows and cards. Keep intra-group spacing noticeably tighter than inter-group gaps.
   - Align icons, text labels, and right-aligned numeric values onto clean vertical columns without stray translation nudges.
   - Keep compact desktop navigation dense (`32px` to `36px` row height, `2px` to `4px` gap between rows, section label margin `24px` top and `8px` bottom, `44x44px` touch floor on coarse pointers).
2. **Color & surface discipline**:
   - Derive surfaces, borders, and text roles (`primary`, `secondary`, `muted`) from a single neutral ramp tinted toward the product's domain context. Keep operational dashboards neutral so charts and data carry color.
   - Restrict chrome accents to 1 or 2 high-signal moments per screen (`>= 4.5:1` contrast for text/accent pairs).
   - Remove multi-hue surface gradients, gradient display text, colored box glows, backdrop radial washes, blurred decorative blobs, glass-highlight frames, and high-contrast neon borders. Replace heavy dividers with subtle `1px` structural hairlines (`6%` to `10%` ink opacity) and dark surface luminance steps. Allow subtle gradients only inside a single neutral tone shift.
3. **Iconography & brand marks**:
   - Replace every decorative emoji in navigation labels, section titles, counts, or status badges with one uniform line-icon set at consistent size (`16px` or `18px`) and stroke (`1.5px` to `1.75px`). Keep fixed icon container widths (`8px` to `10px` gap to label).
   - Strip filler icons next to headings or badge dots that add no state clarity; use clean wordmarks and flat monochrome geometric marks rather than glossy spheres or sparkle tiles.
4. **Copy & numeric hygiene**:
   - Replace vague filler openings and casual greeting headers (`Welcome back!`) with specific screen context or reporting period titles (`Revenue overview · Q4`).
   - Remove exclamation marks (`!`) and trailing periods on headings, subheadings, button labels, stats, and short UI hints. Replace wordy input placeholders (`Search anything...`) with crisp scope labels (`Search orders`).
   - Pair every metric change with a concrete baseline (`+14% vs prior 30d`), standardize decimal formatting across sibling stats (do not mix `$48,210` next to `$124,860.40`), and separate trust claims from sample UI data: omit or verify external social proof (customer counts, uptime claims, logos, testimonials; never invent them), while keeping in-app preview tables filled with coherent domain-realistic sample records (rather than `[X]` or `123,456`) that are never framed as real customer traction.
5. **Typography & formatting**:
   - Limit interface chrome to weights `400` and `500` (`600` rarely); avoid ultra-heavy `700` to `900` headings, wide-tracked `UPPERCASE` micro-labels, italics for emphasis, and negative letter spacing on text under `16px`.
   - Enable `font-variant-numeric: tabular-nums` across financial figures, metrics, dates, and table columns.
6. **Layout & hero composition**:
   - Keep full-bleed desktop shell geometry (`240px` to `280px` sidebar plus fluid content up to `1440px` to `1600px`) on workspace tools instead of shrinking them into narrow centered columns. Organize app screens around the primary decision the user makes rather than stamping a boilerplate sidebar + 4 stat cards + chart + table shell everywhere.
   - Frame initial landing screens as one cohesive composition without hollow bands: prefer a calm scene hero (clear text zone + rising product preview) or an asymmetric split layout with optically centered copy, 1 primary CTA, and at most 1 secondary link. Strip redundant eyebrow pill badges above `<h1>` that echo the headline, keep top navigation quiet (brand mark, core links, 1 CTA plus text login link), and order page sections from actual product content rather than forcing rigid template sequences (3-step explanations, 3-column highlighted pricing, or boilerplate 4-column footers when unnecessary).
   - Stack cleanly on mobile in reading order and simplify dense table/preview rows rather than scaling down unreadable `<= 10px` text.
7. **Components & data-visualization hierarchy**:
   - Compute nested corners with `innerRadius = max(4px, outerRadius - padding)`; reserve pills strictly for small status chips or controls where intentional, never on every button, input, and card. Replace glowing badge counters with muted monospace counts or compact `<kbd>` keycaps, strip decorative colored left-edge card stripes that signal no real state, vary sibling card geometry instead of copy-pasting identical feature boxes, and avoid fake terminal windows or filler activity feeds.
   - Structure dashboards with asymmetric hierarchy: one dominant primary chart (`>= 2/3` content width, `280px` to `360px` height) paired with a narrower ranked list or summary table rather than two matching charts side by side. Choose chart geometry by data semantics (line for trend, bars for comparison, single stacked or horizontal ranked list for share, single meter for goal). Keep grids quiet, ticks monospace, and accent focused on the active series (avoid rainbow bars in single-series charts).
   - Keep compact KPI stat cards focused on clear label, large figure, comparison delta, and optional concrete domain artifact (omit filler mini-sparklines inside every stat card). Maintain distinct visual separation across table header rows, active cells, hovered rows, selected rows, and `:focus-visible` states.
8. **Visuals & motion restraint**:
   - Strip generic decorative shapes (orbs, glowing grids, holograms, floating cubes, stock robots) and idle looping motion (`animate-pulse` / `animate-ping` on static UI, breathing glows, parallax scroll layers, bouncy springs, `transition: all`, and aggressive card `hover:scale`). Retain purposeful compositor-only motion per [motion-and-animation.md](motion-and-animation.md).

---

## 3. Guardrails & Product Distinctiveness Check

- Never rename the product, drop core workflow capabilities, or swap removed visual noise for another passing styling trend (unrequested glassmorphism, heavy noise overlays, or rigid grid clichés).
- Never invent product claims, features, or fake customer metrics.
- **Edit source files directly**: Implement and fix UI and CSS directly in source files rather than running ad-hoc external string-replace patch scripts over styles or components.
- **Every shipped theme must work**: When shipping a theme toggle, verify contrast, focus rings, base styles, and components across every theme mode.
- **Honest interaction verification**: Exercise interactive controls, themes, and narrow viewports and report observed behaviors directly (or state explicitly that verification came from static code inspection when a deliverable cannot be executed).
- Run a final **substitution check**: if replacing the product name on the finished screen would still fit any unrelated software product unchanged, sharpen the headline terminology, surface tinting, focus visual, and signature UI detail so it belongs unmistakably to the active domain.
