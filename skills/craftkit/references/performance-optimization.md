# Web Performance, Media Delivery & Zero-Stall Optimization

Optimize page loads, asset switching, main-thread responsiveness, and HTTP caching together so interfaces respond immediately across desktop and mobile connections. Even high-bandwidth links feel sluggish when uncached multi-megabyte assets decode synchronously during sequential transition gaps.

## 1. Modern Image Formats & Responsive Delivery

Images usually dominate total byte transfer and decode time on public sites and media workspaces. Deliver lean formats tuned per asset role:

- **Format negotiation with `<picture>`**: Serve `AVIF` first, then `WebP`, falling back to `JPEG` or `PNG` inside `<picture>`. Keep original raster assets alongside generated variants so existing URLs, exports, metadata tags, and CMS selectors stay compatible.
- **Responsive `srcset` and explicit `sizes`**: Provide compact viewport variants (such as `960w` alongside `1920w` desktop hero frames) with exact width descriptors and matching `sizes` attributes so mobile devices never download multi-megabyte desktop bitmaps. Never omit `sizes` when declaring `srcset`.
- **Dimension locks and async decoding**: Always declare `width` and `height` (paired with `aspect-ratio` containers) to hold layout space for zero CLS, and use `decoding="async"` on rendered `<img>` tags rather than blocking main-thread `decoding="sync"`.
- **Practical quality targets**: Encode full-bleed photos near WebP `-q 82` and AVIF `-q 62`, and preserve crisp logo edges with higher-precision WebP/AVIF encoding (`-q 85` to `-q 90`). Target `<= 120 KB` for compact viewport hero images and `<= 350 KB` for desktop hero scenes where visual richness permits.

## 2. Zero-Stall Image Switching & Pre-Decoding

Avoid sequential leave-then-enter transitions (`mode="out-in"`) on interchangeable previews, hero sliders, and media inspectors, which leave an empty dark frame before mounting and decoding the next photo:

- **Simultaneous stacked crossfades**: Position entering (`z-index: 2`) and leaving (`z-index: 1`) frames directly on top of each other (`position: absolute; inset: 0;`) inside an explicit aspect-locked `position: relative` container. Crossfade opacity (`200ms` to `280ms`, `cubic-bezier(0.22, 1, 0.36, 1)`) cleanly so the previous frame remains visible while the incoming frame fades over it.
- **Decouple long ambient loops from `<Transition>`**: When pairing a transition wrapper with a multi-second ambient animation (such as a subtle Ken Burns drift), apply the ambient CSS animation to an inner child element and specify transition-based completion on `<Transition>` (`type="transition"`) so leave hooks never wait seconds for `animationend`.
- **Idle and intent pre-warming**: Pre-warm secondary slides, upcoming tab panels, and gallery candidates once initial paint settles (`requestIdleCallback` with a `300ms` fallback) and immediately on `@mouseenter` or `@focus` of trigger tabs.
- **Single-format decoding without wasted requests**: Respect `navigator.connection?.saveData`, deduplicate warmed URLs in a module `Set`, detect client support once (`AVIF` vs `WebP`), resolve the active viewport variant (`960w` vs full width), assign `fetchPriority = 'low'` during idle warmup, and call `img.decode().catch(() => {})` so decoded pixels are ready in GPU memory before the click arrives.

## 3. Resource Priority & Critical Rendering Path

- **Resource hints**: Use `preconnect` sparingly for critical third-party origins (font providers, core APIs), `<link rel="preload" fetchpriority="high">` strictly when a critical LCP background asset is not discoverable in raw HTML (limit page preloads to at most 2 images and 2 to 3 key fonts with `crossorigin`), and `prefetch` only for likely next-route chunks. Follow the mental model: `preconnect` for origins, `preload` for active viewport, `prefetch` for next views.
- **Image fetchpriority discipline**:
  - Apply `fetchpriority="high"` and eager loading exclusively to the 1 or 2 visible above-the-fold LCP images; never add `loading="lazy"` to LCP images.
  - Mark hidden initially offscreen above-the-fold images (secondary carousel frames, closed drawers, mega menus) with `fetchpriority="low"`.
  - Apply `loading="lazy"` cleanly on normal below-the-fold images without pairing `fetchpriority="high"`, and omit redundant `fetchpriority="auto"`.
- **Critical path hygiene**: Inline essential critical styles, defer non-critical third-party scripts near document end, self-host essential font assets where reliable, and avoid CSS `@import` chains that serialize stylesheet loading.

## 4. Rendering Containment, INP & Code Splitting

- **Below-the-fold containment**: On genuinely heavy long pages (hundreds of table rows, deep feeds, or dense media grids), skip offscreen layout and paint work with `content-visibility: auto` paired strictly with `contain-intrinsic-size: auto <estimate>` to avoid `0px` collapse and scrollbar jumps, and restore `content-visibility: visible` inside `@media print`. Never apply `content-visibility: auto` to above-the-fold content or lightweight sections hosting scroll-triggered animations, and always test sequential `Tab` keyboard reachability and full-page rendering across deferred sections.
- **Fast state panel toggling**: When caching heavy tab panels or inactive tables that do not require native find-in-page matching while hidden, prefer `content-visibility: hidden` over expensive teardown/remount cycles where framework state allows.
- **Main-thread task budgeting (INP `50ms` rule)**: Keep synchronous event handlers under `50ms`. For `50ms` to `250ms` client batch processing, yield to input events using `scheduler.yield()` (falling back cleanly to `setTimeout(resolve, 0)`); offload tasks exceeding `250ms` to Web Workers. Avoid layout-thrashing read/write loops and avoid applying global `will-change: transform` outside active transitions.
- **Dynamic imports**: Split heavy rich-text editors, charting packages, PDF/spreadsheet exporters, and route-only widgets with dynamic `import()` so initial views download minimal JavaScript.

## 5. HTTP Caching, Compression & Back-Forward Cache

- **Versioned static assets (`/_nuxt/**`, `/assets/**`)**: Serve immutable hashed JS, CSS, and font bundles with `Cache-Control: public, max-age=31536000, immutable`.
- **Revalidated media assets (`/images/**`)**: Serve optimized images with `Cache-Control: public, max-age=604800, stale-while-revalidate=86400` so repeat swaps and route changes resolve directly from cache.
- **HTML & Back-Forward Cache (`bfcache`)**: Avoid `Cache-Control: no-store` on non-sensitive public pages; prefer `no-cache` or `max-age=0` with server revalidation so browser back/forward navigation restores pages instantaneously. Enable server compression (Brotli and Gzip) for text, SVG, CSS, JS, and JSON responses.

## 6. Verification & Measurement Integrity

Before closing any optimization pass:
1. Measure actual file sizes across original, `WebP`, and `AVIF` directories cleanly.
2. Verify in headless Chromium that `img.currentSrc` resolves to `.avif` or `.webp`, inspect HTTP response status and `Cache-Control` headers, measure real image swap latency cleanly without empty container gaps, verify zero CLS/overflow and `reducedMotion: 'reduce'` safety, and never invent unmeasured timing scores.
