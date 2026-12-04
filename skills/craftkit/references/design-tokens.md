# Design Tokens & Surface Scales

Use existing project tokens first when working inside an established codebase. When starting from scratch, select one surface ramp below based on product character.

## 1. Surface & Ink Ramps (WCAG AA Pre-Verified)

Every foreground/background pairing in the tables below meets WCAG 2.2 AA (`>= 4.5:1` for text, `>= 3.0:1` for interactive control borders).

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

---

## 2. Spacing Scale (4px Base)

Stick to fixed increments and remove arbitrary pixel offsets like `13px` or `19px`:

| Step | Value | Common Application |
| :--- | :--- | :--- |
| `space-1` | `4px` | Tight icon-to-badge gaps, inline micro padding |
| `space-2` | `8px` | Icon-to-label spacing, dense sidebar row gaps |
| `space-3` | `12px` | Compact control padding, stacked form helper spacing |
| `space-4` | `16px` | Standard card padding (mobile), grid gutters |
| `space-5` | `20px` | Medium card padding, panel header spacing |
| `space-6` | `24px` | Desktop card padding, sidebar section top margin |
| `space-8` | `32px` | Section separation inside pages |
| `space-12` | `48px` | Major layout group breaks |
| `space-16` | `64px` | Landing section vertical padding (compact) |
| `space-24` | `96px` | Landing hero vertical breathing room (desktop) |

---

## 3. Typography & Hierarchy

1. **Font pairing**: Use at most two font families per product: one primary UI sans (or editorial serif) plus one monospace face for code, keys, IDs, and tabular metrics.
2. **Weights**: Rely on `400` (regular) for body and `500` (medium) for controls and section headings. Reserve `600` (semibold) for rare high-level emphasis. Avoid `700` to `900` weights in normal app chrome.
3. **Letter spacing**: Keep tracking at `0` for `16px` and below; apply subtle `-0.015em` to `-0.025em` only on large display headlines (`>= 28px`). Avoid wide-tracked `UPPERCASE` micro-labels that reduce scannability.
4. **Numeric alignment**: Apply `font-variant-numeric: tabular-nums` to KPI cards, invoice tables, timestamps, and prices so columns line up vertically.

---

## 4. Nested Radii & Elevation

| Element | Outer Radius | Inner Element Guidance |
| :--- | :--- | :--- |
| Small controls (inputs, buttons) | `8px` | Inner icon chips `4px` (`padding: 4px`) |
| Cards and list containers | `12px` to `16px` | Nested buttons/badges `6px` to `8px` |
| Modals, drawers, feature shells | `16px` to `20px` | Inner cards `8px` to `12px` |

- **Light theme depth**: Prefer `1px solid` hairline borders paired with tight neutral shadows (`0 1px 2px rgba(9, 9, 11, 0.05)`).
- **Dark theme depth**: Separate layers by stepping background luminance (`#09090b` -> `#111114` -> `#18181b`) plus `1px` structural borders (`#27272a`) and an optional crisp top edge (`inset 0 1px 0 rgba(255, 255, 255, 0.06)`). Avoid neon or colored outer glows.

---

## 5. Motion Tokens

| Transition Type | Duration | Easing |
| :--- | :--- | :--- |
| Hover, focus ring, color change | `120ms` to `160ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Popover, dropdown, tooltip | `160ms` to `220ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Drawer, modal entrance | `240ms` to `320ms` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Active button press feedback | `90ms` | `scale(0.98)` on pointer down |

Always wrap non-essential animations and transitions in `@media (prefers-reduced-motion: reduce)` so reduced-motion users see instant state transitions without spatial travel.
