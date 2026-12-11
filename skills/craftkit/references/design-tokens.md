# Design Tokens & Surface Scales

Use existing project tokens first when working inside an established codebase. When starting from scratch, select one tinted surface ramp below matching the product domain. Keep operational workspaces on quiet neutral steps so charts and product imagery carry chromatic richness.

## 1. Surface & Ink Ramps (WCAG AA Pre-Verified)

Every foreground/background pairing below meets WCAG 2.2 AA (`>= 4.5:1` for text and accents, `>= 3.0:1` for interactive control borders).

### Cool Slate (Tools, Dashboards, Developer Consoles)

| Token Role | Light Hex | Dark Hex | Usage |
| :--- | :--- | :--- | :--- |
| `bg-canvas` | `#fafafa` | `#09090b` | Root viewport background |
| `bg-surface` | `#ffffff` | `#111114` | Primary cards, panels, dialogs |
| `bg-elevated` | `#f4f4f5` | `#18181b` | Sidebars, table headers, subtle hover |
| `border-subtle` | `#e4e4e7` | `#27272a` | Decorative card dividers and section rules |
| `border-control` | `#71717a` | `#71717a` | Input outlines and interactive control borders (`>= 3.0:1` UI contrast) |
| `ink-primary` | `#18181b` | `#fafafa` | Headings, primary values, body copy |
| `ink-secondary` | `#52525b` | `#d4d4d8` | Descriptions, subheadings, secondary labels |
| `ink-muted` | `#57606a` | `#a1a1aa` | Timestamps, table captions, helper hints |
| `accent-ink` | `#1d4ed8` | `#60a5fa` | Inline text links and active tab indicators |
| `accent-fill` | `#1d4ed8` | `#2563eb` | Primary action fill (pair with `#ffffff` text) |
| `status-success` | `#15803d` | `#4ade80` | Positive delta and passed check labels |
| `status-warning` | `#b45309` | `#fbbf24` | Pending state and caution notices |
| `status-danger` | `#b91c1c` | `#f87171` | Destructive actions and error states |

### Enterprise Cobalt (Approachable B2B SaaS, Fintech, Operations)

| Token Role | Light Hex | Dark Hex | Usage |
| :--- | :--- | :--- | :--- |
| `bg-canvas` | `#f7f8f9` | `#161a1d` | Root canvas, quiet app backdrop, subtle headers |
| `bg-surface` | `#ffffff` | `#1d2125` | Cards, panels, dialogs, top navigation bar |
| `bg-elevated` | `#f1f2f4` | `#22272b` | Subtle neutral chips, input wells, hover states |
| `border-subtle` | `#dcdfe4` | `#2c333a` | Card hairlines, dividers, muted tags |
| `border-control` | `#758195` | `#758195` | Interactive input and button outlines (`>= 3.7:1` UI contrast) |
| `ink-primary` | `#172b4d` | `#f1f2f4` | Primary headings, body values, dark terminal strips |
| `ink-secondary` | `#44546f` | `#b6c2cf` | Descriptions, body paragraphs, tab labels |
| `ink-muted` | `#626f86` | `#9fadbc` | Supporting hints, timestamps, table metadata |
| `accent-ink` | `#0055cc` | `#579dff` | Links, selected nav labels, featured pricing ink (`#e9f2ff` light tint) |
| `accent-fill` | `#0c66e4` | `#579dff` | Primary CTA fill (pair with `#ffffff` light, `#1d2125` dark) |
| `status-success` | `#216e4e` | `#4bce97` | Verified checks and completion pills (`#dcfff1` tint, `#7ee2b8` border) |
| `status-warning` | `#7f5f01` | `#f5cd47` | Review gates and draft notices (`#fff7d6` tint, `#f5cd47` border) |
| `status-danger` | `#ae2e24` | `#f87168` | Validation errors and destructive triggers (`#ffeceb` tint, `#fd9891` border) |
| `status-info` | `#5e4db2` | `#b8acf6` | Schema, XML, and compliance badges (`#f3f0ff` tint, `#b8acf6` border) |

### Warm Stone (Editorial, Documentation, Product Landing Pages)

| Token Role | Light Hex | Dark Hex | Usage |
| :--- | :--- | :--- | :--- |
| `bg-canvas` | `#faf9f6` | `#121110` | Root viewport background |
| `bg-surface` | `#ffffff` | `#1a1816` | Primary cards and reading sheets |
| `bg-elevated` | `#f3f1ec` | `#23201d` | Callout blocks and subtle navigation bars |
| `border-subtle` | `#e7e5e4` | `#292524` | Hairline structural separators |
| `border-control` | `#78716c` | `#78716c` | Interactive input and checkbox borders |
| `ink-primary` | `#1c1917` | `#f5f5f4` | Headlines and body text |
| `ink-secondary` | `#44403c` | `#d6d3d1` | Lead paragraphs and card summaries |
| `ink-muted` | `#57534e` | `#a8a29e` | Bylines, dates, and metadata |
| `accent-ink` | `#9a3412` | `#fb923c` | Editorial links and active markers |
| `accent-fill` | `#9a3412` | `#c2410c` | Primary CTA fill (pair with `#ffffff` text) |

### Deep Ink (Telemetry, Night Operations, Analytical Consoles)

| Token Role | Light Hex | Dark Hex | Usage |
| :--- | :--- | :--- | :--- |
| `bg-canvas` | `#f5f7fb` | `#080c14` | Root viewport background |
| `bg-surface` | `#ffffff` | `#101624` | Primary cards, panels, chart containers |
| `bg-elevated` | `#ebeff6` | `#182133` | Sidebars, active rows, table headers |
| `border-subtle` | `#dbe3ef` | `#243047` | Hairline dividers and frame strokes |
| `border-control` | `#64748b` | `#64748b` | Input and control outlines (`>= 3.8:1` contrast) |
| `ink-primary` | `#0f172a` | `#f1f5f9` | Headings, primary figures, main copy |
| `ink-secondary` | `#334155` | `#cbd5e1` | Summaries and secondary labels |
| `ink-muted` | `#475569` | `#94a3b8` | Axis labels, timestamps, muted metadata |
| `accent-ink` | `#0f766e` | `#2dd4bf` | Active series highlights and inline links |
| `accent-fill` | `#0f766e` | `#2dd4bf` | Primary CTA fill (pair with `#ffffff` on light, `#080c14` on dark) |

---

## 2. Spacing Scale & Navigation Density (`4px` Base)

Stick to deliberate increments (`4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128`). Use `2px` adjustments only inside tight small controls or optical centering, and strip irregular offsets like `mt-[13px]` or `h-[31px]`.

| Step | Value | Common Application |
| :--- | :--- | :--- |
| `space-1` | `4px` | Tight icon-to-badge gaps, inline micro padding |
| `space-2` | `8px` | Icon-to-label gap, section-heading-to-first-item gap, sidebar item gaps |
| `space-3` | `12px` | Compact control padding, stacked helper text separation |
| `space-4` | `16px` | Compact panels, mobile page edge padding, tight grid gutters |
| `space-5` | `20px` | Medium card padding, panel header spacing |
| `space-6` | `24px` | Desktop card padding, sidebar group top margin, page edge base |
| `space-8` | `32px` | Wide desktop edge padding, in-page block separation |
| `space-12` | `48px` | Major section breaks and compact mobile hero clearance |
| `space-16` | `64px` | Marketing band vertical padding (compact) |
| `space-24` | `96px` | Desktop hero vertical breathing room (`96px` to `128px`) |

### Navigation & Workspace Shell Density

- **App shell**: Desktop sidebar `240px` to `280px` wide; fluid content region capped between `1440px` and `1600px` with `24px` to `32px` page padding; compact sticky top bars `56px` to `64px` tall.
- **Navigation rows**: Desktop pointer rows `32px` to `36px` tall (`2px` to `4px` row gaps), expanding to `44px` minimum height on coarse touch pointers; uniform fixed icon column width so labels align vertically.
- **Section rhythm**: Place grouped headings closer to their own rows than to preceding groups (`24px` top spacing, `8px` bottom spacing).
- **Dashboard chart proportions**: Make the primary chart `>= 2/3` of workspace width and `280px` to `360px` tall; pair beside a narrower ranked list or compact table rather than duplicate twin charts.

---

## 3. Typography, Pairings & Numeric Format

### Character-Driven Font Pairings

Match typography to product domain character rather than defaulting blindly to one web font (for right-to-left scripts, select native families from [rtl-and-i18n.md](rtl-and-i18n.md)):

| Character | Interface Family | Optional Partner |
| :--- | :--- | :--- |
| Technical, exact, structured | `Geist`, `IBM Plex Sans`, `Inter` | `Geist Mono`, `IBM Plex Mono`, `JetBrains Mono` |
| Approachable B2B SaaS, fintech | `Plus Jakarta Sans`, `Inter` | `JetBrains Mono` (`tabular-nums` for IDs, currency, code) |
| Warm, approachable, clear | `Instrument Sans`, `DM Sans`, `Figtree` | `Instrument Serif` or `Newsreader` (display headlines only) |
| Editorial, literary, publishing | `IBM Plex Sans` or `Instrument Sans` | `Newsreader`, `Instrument Serif`, or `Fraunces` (display only) |
| Expressive, developer-forward | `Space Grotesk`, `Bricolage Grotesque` | Monospace face for short metadata |

Reserve display serifs strictly for large headings (`>= 28px`), never buttons, table headers, or form labels.

### Type Scale & Constraints

| Role | Size | Line Height | Weight |
| :--- | :--- | :--- | :--- |
| Metadata, keycaps, counts | `12px` | `16px` | `400` (`mono` welcome) |
| Secondary copy, captions | `13px` to `14px` | `20px` | `400` |
| Body copy, navigation rows | `14px` to `15px` | `20px` to `22px` | `400` to `500` |
| Brand wordmark | `16px` to `18px` | `1.0` | `500` to `600` |
| Hero lead subtitle | `18px` to `20px` | `28px` to `30px` | `400` (`<= 36rem` measure) |
| KPI / stat figures | `28px` to `32px` | `1.0` | `500` (`tabular-nums`) |
| Page title | `28px` to `36px` | `1.15` | `400` to `500` |
| Hero display headline | `56px` to `72px` (`36px` to `44px` mobile) | `1.02` to `1.08` | `400` to `500` |

- **Weights & hierarchy**: Lean on `400` and `500` (`600` rarely) plus surface/ink contrast; avoid `700` to `900` headings in standard interface chrome, italic emphasis, and wide-tracked `UPPERCASE` labels.
- **Tracking**: Keep `0` letter spacing on body and small UI text (`< 16px`), applying slight negative tracking (`-0.015em` to `-0.03em`) solely to large display headlines (`>= 28px`).
- **Numeric consistency**: Enable `font-variant-numeric: tabular-nums` and standardize decimal precision across sibling figures (`$48,210` alongside `$124,860`, not mixed `$124,860.40`).

---

## 4. Nested Radii, Buttons & Surface Depth

| Element | Outer Radius | Inner Element Guidance |
| :--- | :--- | :--- |
| Tags, keycaps, mini icon chips | `4px` to `6px` | Match enclosing `4px` inner clearance |
| Buttons, form inputs, rows | `8px` to `10px` | Inner icon chips `4px` |
| Cards and list containers | `12px` to `16px` | Nested controls `6px` to `8px` |
| Modals, drawers, feature shells | `14px` to `20px` | Nested cards `8px` to `12px` |

Always satisfy `innerRadius = max(4px, outerRadius - padding)`, and avoid applying full pill rounding (`9999px`) uniformly to cards, search fields, and action buttons.

- **Button sizing**: Size hero CTAs `44px` to `48px` tall (`16px` to `20px` horizontal padding) and dense desktop navigation actions `32px` to `36px` tall (`44px` touch floor on coarse pointers).
- **Light theme depth**: Prefer `1px solid` hairline borders paired with tight neutral shadows (`0 1px 2px rgba(9, 9, 11, 0.05)` and `0 8px 24px rgba(9, 9, 11, 0.06)` for popovers).
- **Dark theme depth**: Separate layers through luminance steps (`bg-canvas` -> `bg-surface` -> `bg-elevated`), subtle `1px` hairlines, and crisp inner top edge highlights (`inset 0 1px 0 rgba(255, 255, 255, 0.08)` on active rows or buttons). High-contrast off-white primary buttons (`#f1f5f9` fill with dark `#080c14` ink) often anchor dark toolbars cleaner than saturated fills. Avoid colored outer glows.

---

## 5. Motion Tokens

| Transition Type | Duration | Easing |
| :--- | :--- | :--- |
| Hover, press, focus ring, toggle | `120ms` to `180ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Popover, menu, tooltip, toast | `160ms` to `220ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Drawer, modal, sheet, entrance | `240ms` to `500ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Active button press feedback | `90ms` | `scale(0.97)` to `scale(0.98)` |
| Stagger step across sibling items | `40ms` to `60ms` | Cap stagger chains at `6` items max (`<= 180ms` total) |

Keep non-essential spatial motion gated behind `@media (prefers-reduced-motion: no-preference)`. See [motion-and-animation.md](motion-and-animation.md) for top-layer dialog and scroll-reveal patterns.
