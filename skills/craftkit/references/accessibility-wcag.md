# WCAG 2.2 AA & Keyboard Accessibility Reference

Accessibility is built into semantic markup and color choices from the first commit rather than bolted on before launch.

## 1. Contrast Thresholds & Audit Workflow

| Element Category | WCAG 2.2 AA Minimum | WCAG 2.2 AAA Target |
| :--- | :--- | :--- |
| Normal text (`< 18px` regular, `< 14px` bold) | `4.5:1` | `7.0:1` |
| Large text (`>= 18px` regular or `>= 14px` bold) | `3.0:1` | `4.5:1` |
| UI components (input borders, switches, checkboxes, focus rings, meaningful icons) | `3.0:1` | `3.0:1` |
| Disabled controls and purely decorative dividers | Exempt (still keep disabled cues distinct via opacity + cursor) | N/A |

Verify every custom pair with the bundled script before finalizing CSS tokens:

```bash
python3 skills/craftkit/scripts/contrast_audit.py "#52525b" "#fafafa"
python3 skills/craftkit/scripts/contrast_audit.py --pair "#18181b:#ffffff" --pair "#71717a:#18181b" --level ui
```

When text overlays photography, illustrations, or charts, place a gradient scrim (`rgba(9, 9, 11, 0.65)` for light text) behind the text container and measure contrast against the worst-case pixel behind the text. Avoid the grey-on-grey trap (muted grey inks over elevated grey surfaces often drop under `4.5:1` contrast) and always compare unrounded WCAG ratios (`4.498:1` displays as `4.50` yet still fails the `4.5:1` AA floor).

Never rely on color hue alone for errors, success, or status badges; pair every color cue with clear text, an icon, or a pattern so colorblind and forced-colors users receive the exact same meaning.

---

## 2. Semantic HTML Selection

Choose native controls so keyboard navigation, screen-reader roles, and form submission work by default:

| User Interaction | Required Element | Avoid |
| :--- | :--- | :--- |
| In-page action, submit, toggle, modal trigger | `<button type="button">` or `<button type="submit">` | `<div onClick>`, `<span role="button">` |
| Route transition or external URL | `<a href="...">` | `<button>` wrapping window navigation |
| Form field caption | `<label for="input-id">` | Placeholder text alone without a visible label |
| Mutually exclusive options (2 to 5 choices) | `<input type="radio">` inside `<fieldset><legend>` | Clickable styled cards without radio inputs |
| Modal overlay or confirmation sheet | `<dialog>` or `role="dialog" aria-modal="true"` | Floating `<div>` without focus trap |
| Page navigation | `<nav aria-label="Primary">` | Plain nested `<div>` lists |

---

## 3. Keyboard Navigation & Focus Management

1. **Visible focus indicators**: Never write `outline: none` unless immediately paired with a `:focus-visible` rule that provides at least `2px` outline or ring with `>= 3.0:1` contrast against adjacent surfaces.
2. **Logical tab order**: DOM order must match visual reading order. Avoid positive `tabindex` values (`tabindex="1"`). Use `tabindex="-1"` only for programmatic focus targets (dialog headers, skip links).
3. **Interactive component keyboard contracts**:
   - **Dialogs & Drawers**: Move focus inside the overlay when opened, keep `Tab` cycling within the overlay (`inert` on background content), close on `Escape`, and return focus to the exact trigger element on close.
   - **Dropdown Menus**: Open via `Enter`, `Space`, or `ArrowDown`; move between items with `ArrowUp`/`ArrowDown`; dismiss on `Escape` or outside click.
   - **Tabs**: Support `ArrowLeft`/`ArrowRight` across tab triggers (`role="tablist"`, `role="tab"`, `aria-selected`, `role="tabpanel"`).
4. **Skip link**: Long navigation headers on full web pages should include a skip-to-content link (`<a href="#main-content">Skip to main content</a>`) visible on focus.
5. **Confirmation dialog safety contract**: Gate consequential and irreversible actions (sign-out, deletion, state reset, RSVP reservation or cancellation, reward redemption, payment verification, subscription renewal, publishing moderation items, and campaign dispatch) behind an accessible `<dialog>` confirmation modal rather than `window.alert()` or `window.confirm()`. Keep default initial focus on `Cancel` so accidental `Enter` presses do not trigger the mutation, stack confirmation dialogs in the top layer after any parent detail `<dialog>` in DOM order, distinguish `danger` from `primary` confirmation tones, and state the specific record, amount, or recipient count inside the dialog body.
6. **Focus not obscured (WCAG 2.2 AA 2.4.11)**: Sticky headers, fixed bottom navs, and floating banners must never hide the focused control while tabbing; apply `scroll-margin-top` and `scroll-margin-bottom` matching shell clearance.
7. **Dragging alternatives (WCAG 2.2 AA 2.5.7)**: Pair every drag-and-drop, sortable list, or slider interaction with single-pointer click or keyboard controls (move buttons, steppers, or menu actions).
8. **Minimum target floor**: Maintain `>= 44x44px` on touch controls and never drop compact desktop icon controls below the WCAG 2.2 AA `24x24px` target and spacing floor.

---

## 4. Screen Reader & Document Rules

- **Icon-only buttons**: Always provide an accessible name via `aria-label` (for example `aria-label="Close settings dialog"`) and mark decorative inner SVG icons with `aria-hidden="true"`.
- **Live feedback**: Announce async toast messages, form error summaries, and loading completions using `aria-live="polite"` (or `role="alert"` for urgent validation errors).
- **Cursor cues**: Set `cursor: pointer` once in the base CSS layer for enabled native interactive controls (`button`, `summary`, `select`, checkbox/radio labels, `[role="button"]`), since CSS resets such as utility CSS preflight resets default `<button>` to an arrow cursor; pair disabled controls with `cursor: not-allowed` and `disabled` or `aria-disabled="true"`.
- **Zoom & mobile keyboard reflow**: Verify layouts hold cleanly at `200%` text zoom without `overflow: hidden` clipping expanding text, and ensure focused mobile form inputs scroll visibly above the on-screen keyboard with adequate bottom clearance.
- **Document metadata**: Include `<html lang="...">`, unique `<title>`, one `<h1>` per view, valid heading nesting (`h1 -> h2 -> h3` without skipped levels), and do not disable pinch-to-zoom (`maximum-scale=1` or `user-scalable=no`).
