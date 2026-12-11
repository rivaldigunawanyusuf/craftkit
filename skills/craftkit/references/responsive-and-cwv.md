# Fluid Responsive Layouts & Core Web Vitals

Interfaces should adapt smoothly across viewports rather than compressing desktop sidebars onto mobile phones or leaving broken half-widths on tablets.

## 1. Breakpoint & Reflow Architecture

Plan explicit layout behavior across three tiers:

| Tier | Width Range | Layout Pattern |
| :--- | :--- | :--- |
| **Compact (Phone)** | `< 640px` | Single-column stack, collapsible slide-over nav sheet, full-width primary buttons, compact spacing (`16px` page padding) |
| **Medium (Tablet / Split Screen)** | `640px` to `1024px` | 2-column card grids, persistent rail or toggleable drawer, condensed table columns |
| **Wide (Desktop)** | `> 1024px` | Full app shell (`240px` to `280px` sidebar + fluid workspace capped at `1440px` to `1600px`), multi-column split views |

### Mobile Reflow Rules

1. **Content-driven multi-state breakpoints & zero horizontal overflow**: Place breakpoints where columns or cards actually stop reading cleanly rather than relying on a brittle 2-state jump that leaves tablets (`600px` to `1024px`) as an oversized single column or cramped desktop grid. Test at `360px`, `375px`, and `768px`, applying `min-w-0`, `overflow-wrap: anywhere`, and `overflow-x: auto` around wide code or data containers; never hide overflowing content with accidental `overflow: hidden` clipping. Keep CSS grids fluid with `minmax()` or `auto-fit` tracks that collapse cleanly rather than locking fixed-pixel `grid-template-columns` or forcing 12-column spans onto mobile views.
2. **Fluid typography & mobile spacing register**: Use CSS `clamp()` for large display headings (for example `font-size: clamp(1.75rem, 3vw + 1rem, 3rem)`) and step down desktop section padding (`96px`/`128px`) to compact mobile spacing so phones never scroll through tall empty gaps. Keep body text at `15px` to `16px` and avoid micro labels under `11px`.
3. **Touch targets, spacing gaps & hover parity**: Ensure clickable links, icon buttons, pagination controls, and checkboxes provide at least `44x44px` hit targets separated by clear spacing gaps so adjacent controls do not mis-tap. Give every hover-only menu, reveal, or tooltip a tap/click equivalent with visible `:active` feedback, and label mobile menu toggles clearly (avoid bare unlabeled hamburger icons when primary navigation is hidden).
4. **Safe viewport height**: Use `min-height: 100dvh` instead of rigid `height: 100vh` so mobile browser address bars do not clip bottom controls or create double scrollbars.
5. **Tables on narrow viewports**: Wrap data tables in an explicitly labeled horizontal scroll container (`overflow-x: auto`) or reformat rows into stacked key-value cards below `640px` when comparison across columns is not strictly required.
6. **Single-source shell clearance**: Manage top, side, and bottom clearance in one shared `<main>` shell across phone, tablet (`640px` to `1024px`), and desktop (`> 1024px`) rather than stripping top padding (such as `md:pt-0`) inside child views while a compact sticky header is still visible at tablet widths. Maintain at least `20px` breathing room below sticky headers and sufficient bottom padding above fixed mobile navigation bars.
7. **Media overlay badge zoning**: When positioning status pills or tags over card media containers (photos or gradient fallback banners), reserve top inset clearance (`pt-14` on stacked fallback headers) or group badges inside normal flow so corner pills never overlap headings or dates.

---

## 2. Core Web Vitals Engineering Rules

### Largest Contentful Paint (LCP)

- Give the primary hero `<img>` `fetchpriority="high"` and `decoding="async"`, and **never** add `loading="lazy"` to above-the-fold hero imagery.
- Preload critical self-hosted font files (`<link rel="preload" as="font" crossorigin>`) or use `font-display: swap` / `optional` to avoid invisible text blocking initial paint.
- Avoid putting synchronous third-party scripts in `<head>`; defer non-critical analytics or widgets.
- Server-render or inline critical above-the-fold HTML instead of locking initial hero content behind a client-side splash spinner.

### Cumulative Layout Shift (CLS)

- Set explicit `width` and `height` HTML attributes (or CSS `aspect-ratio`) on every image, video, chart wrapper, and avatar.
- Reserve fixed minimum dimensions (`min-height`) for asynchronously fetched widgets, skeletons, and banners so loaded data does not push surrounding buttons down while the user clicks.
- Animate modals, drawers, and toasts using `transform` and `opacity` rather than inserting layout-shifting blocks at the top of the document flow.

### Interaction to Next Paint (INP)

- Keep click/input handlers light; debounce live filter inputs (`150ms` to `250ms`) when filtering large lists client-side.
- Virtualize long tables or logs exceeding ~200 rows instead of mounting thousands of DOM nodes synchronously.
- Use CSS transitions for hover and drawer states instead of JavaScript `requestAnimationFrame` loops for basic UI state.

### Web Document & Runtime Baseline

- Begin HTML documents with `<!doctype html>`, `<meta charset="utf-8">`, zoom-safe `<meta name="viewport" content="width=device-width, initial-scale=1">`, and zero duplicate `id` attributes.
- Avoid deprecated blocking APIs (`document.write`, synchronous `XHR`, `unload` listeners) and register non-canceling scroll and touch listeners with `{ passive: true }`.

For modern image formats (`AVIF`/`WebP`), responsive `srcset` sizing, simultaneous zero-stall media crossfades, idle `img.decode()` warming, HTTP cache headers, and INP `50ms` task budgeting, see [performance-optimization.md](performance-optimization.md).

### Reporting Integrity

Never invent or guess synthetic audit scores (`99/100`), LCP millisecond timings, or bundle size numbers. Report only real measurements obtained from running actual build, browser DevTools, or CLI tools.
