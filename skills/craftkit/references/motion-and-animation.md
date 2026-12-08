# Motion and animation standards

Treat motion as functional visual feedback: orient users across state changes, smooth media swaps, and clarify spatial hierarchy without slowing interactive workflows. Every visual implementation should ship with purposeful motion defaults across public-facing and operational screens.

## 1. Timing tiers by surface

Pair animation pacing with user intent rather than applying one speed everywhere:

- **Operational, admin, and workspace interfaces** (`120ms` to `220ms`): Use crisp `120ms` to `160ms` transitions for hover states, buttons, badges, and tooltips, and `160ms` to `220ms` (`cubic-bezier(0.22, 1, 0.36, 1)`) for tab panels, charts, dialogs, drawers, toasts, and image preview swaps so repeat operator tasks feel immediate.
- **Public and editorial showcase interfaces** (`240ms` to `520ms`): Use composed `240ms` to `380ms` transitions for card hover lifts, cross-fades, and route transitions, and up to `520ms` ease-out for below-the-fold scroll reveals and hero entrance choreography.
- **Tactile press feedback**: Apply `90ms` ease-out with `scale(0.98)` on active primary interactive controls.

## 2. Compositor-only properties

- Animate only GPU-composited properties: `opacity`, `transform`, `translate`, `scale`, `clip-path`, and `mask-image` (plus instantaneous color shifts like `color`, `background-color`, and `border-color`).
- Never use `transition: all` and never animate layout geometry (`width`, `height`, `top`, `left`, `margin`, `padding`).
- For progress indicators, segmented meters, and horizontal or vertical bar charts, animate `transform: scaleX(...)` or `scaleY(...)` from `transform-origin` instead of transitioning `width` or `height`.

## 3. Image loading, hover, and carousel choreography

- **Zero-stall stacked media swaps**: Avoid `mode="out-in"` swaps that clear a container to a blank frame while the next photo mounts and decodes. Stack entering (`z-index: 2`) and leaving (`z-index: 1`) frames via `position: absolute; inset: 0;` inside an aspect-locked `position: relative` wrapper so the previous image stays visible under a `200ms` to `280ms` opacity crossfade (`scale(1.012) -> scale(1)`). Pair this with idle and hover/focus `img.decode()` pre-warming per [performance-optimization.md](performance-optimization.md).
- **Card media hover**: Contain media inside `overflow: hidden` frames and scale the image gently (`scale(1.03)` over `320ms` ease-out) paired with a restrained container elevation (`translateY(-2px)` and subtle shadow shift) on hover. Keep trailing arrow icons shifting `3px` right on group hover.
- **Hero slide transitions and ambient motion**: Combine stacked crossfades with slight scale easing between active hero slides. Keep any ambient slow zoom (Ken Burns `scale(1) -> scale(1.045)`) on an inner child element while declaring transition-based completion (`type="transition"`) on the outer `<Transition>` wrapper so leave phases never stall waiting on a multi-second CSS animation; keep ambient zoom inside `@media (prefers-reduced-motion: no-preference)` and pause it immediately when paused.
- **Accessible autoplay controls (WCAG 2.2.2)**: Any auto-advancing carousel or banner running longer than 5 seconds must pause on hover or focus and include a dedicated Pause/Play button. Update its accessible label dynamically (for example `"Pause slideshow"` vs `"Play slideshow"`) and omit `aria-pressed` when the button label already toggles state.

## 4. Scroll-triggered reveals

- Use subtle vertical travel (`12px` to `16px`) fading from `opacity: 0` to `1` over `480ms` to `520ms` (`cubic-bezier(0.22, 1, 0.36, 1)`), with restrained sibling staggers capped under `180ms` total.
- Never hide above-the-fold hero content or elements already intersecting the initial viewport (`rect.top < viewportHeight * 0.92 && rect.bottom > 0`). Mark initial-viewport elements visible immediately on mount so Largest Contentful Paint (LCP) is unaffected.
- In server-rendered frameworks, register scroll-reveal directives universally and return empty SSR props so initial HTML renders visible at `opacity: 1` with zero hydration warnings.
- When pairing progressive native scroll-driven CSS (`@supports ((animation-timeline: view()) and (animation-range: entry))`, writing `animation-timeline` after `animation`) with `IntersectionObserver`, keep the same restrained displacement and fallback visibility guarantee if observers do not fire.

## 5. Top-layer dialogs, drawers, and toasts

- Animate native `<dialog>` panels and `::backdrop` overlays with `@starting-style` and discrete property transitions instead of mounting unstyled jumps:

```css
:where(dialog[open]) {
  opacity: 1;
  transform: translateY(0) scale(1);
}

:where(dialog) {
  opacity: 0;
  transform: translateY(8px) scale(0.985);
  transition: opacity 220ms cubic-bezier(0.22, 1, 0.36, 1),
    transform 220ms cubic-bezier(0.22, 1, 0.36, 1),
    display 220ms,
    overlay 220ms;
  transition-behavior: allow-discrete;
}

@starting-style {
  :where(dialog[open]) {
    opacity: 0;
    transform: translateY(8px) scale(0.985);
  }
}
```

- Declare `transition-behavior: allow-discrete;` as a separate property after any `transition` shorthand so browser compatibility stays intact across CSS preprocessors.
- Wrap toast queues in a list transition (`TransitionGroup`) so alerts slide cleanly from their corner anchor on enter and exit cleanly on dismiss.

## 6. Route transitions and state panels

- Apply clean `out-in` route transitions (`160ms` exit, `200ms` enter, opacity + `6px` vertical drift) between pages.
- Apply fast `140ms` to `180ms` fades with `4px` to `6px` vertical offset across filterable panels, tab views, KPI metric updates, and analytics chart swaps.

## 7. Reduced motion without broken states

- Never use global `* { animation-duration: 0.01ms !important }` rules, which disrupt programmatic transition-end hooks and animation state cleanup.
- Instead, scope continuous ambient motion and spatial translations inside `@media (prefers-reduced-motion: no-preference)`. Inside `@media (prefers-reduced-motion: reduce)`:
  - Force all scroll-reveal elements to `opacity: 1` and `transform: none`.
  - Remove spatial travel (`translate` and `scale` movement) from page, panel, dialog, toast, and image-swap transitions, retaining only a brief `120ms` opacity fade or instant swap.
  - Disable continuous decorative loops and ambient Ken Burns zoom.
