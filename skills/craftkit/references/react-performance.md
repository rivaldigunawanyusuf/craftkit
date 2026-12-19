# Component-framework and SSR performance

Prioritized performance patterns for component-based web frameworks, server-rendered routes, and client state. Pair with [performance-optimization.md](performance-optimization.md) for media delivery, compression, and HTTP caching, and [systems-performance.md](systems-performance.md) for general profiling and memory budgets.

## 1. Eliminate async waterfalls (critical)

- Check cheap synchronous guards before awaiting remote flags, sessions, or database calls.
- Defer `await` into the exact branch where the resolved value is actually needed.
- Parallelize independent async calls with `Promise.all()`; for partial dependency graphs, start independent promises early and await them together late.
- Stream slow subtrees behind async suspense/loading boundaries instead of blocking the whole route response.

## 2. Bundle size control (critical)

- Import directly from source modules instead of large barrel files that pull unused exports into client bundles.
- Prefer statically analyzable import and filesystem paths so bundlers avoid over-tracing directories.
- Dynamically import heavy editors, charts, maps, and modal flows only when needed.
- Defer non-critical analytics, logging, and third-party widgets until after initial hydration.
- Preload route chunks or heavy modules on hover/focus intent for instant perceived navigation.

## 3. Server rendering and RSC efficiency (high)

- Authenticate and authorize every server action and mutation endpoint identically to public API routes; never rely on UI hiding or client state.
- Deduplicate repeated data reads within a single request using request-scoped memoization, and bound cross-request caches with explicit LRU limits and invalidation.
- Minimize and deduplicate serialized props passed across server-to-client boundaries; send only fields the client renders.
- Hoist static file I/O (fonts, schemas, templates) to module initialization rather than reading per request.
- Never store mutable per-request state at module scope in SSR or concurrent server handlers.
- Restructure component trees to parallelize sibling and nested fetches instead of serializing parent-then-child waterfalls.
- Move non-blocking side effects (audit logs, notifications, analytics) to post-response hooks where supported.

## 4. Client fetching and storage (medium-high)

- Deduplicate concurrent client fetches through a shared cache/request layer rather than ad-hoc effect fetches.
- Share single global window/document event listeners and mark scroll/touch/wheel listeners `passive: true`.
- Keep browser storage payloads minimal, versioned (`v1`, `v2`), and read via cached accessors.

## 5. Re-render and rendering hygiene (medium)

- Derive computed values during render instead of synchronizing copies via effects; put interaction logic inside event handlers rather than effects.
- Do not subscribe a component to state read only inside callbacks.
- Use functional state updates for stable callbacks and lazy initializer functions for expensive initial state.
- Use primitive effect dependencies and split unrelated hooks by independent dependency groups.
- Avoid memoizing trivial primitives; extract and memoize only genuinely expensive subtrees with hoisted default non-primitive props.
- Use non-urgent transitions or deferred values for expensive filtering/list updates, and refs for high-frequency transient values.
- Never define child component types inside another component render function.
- Use `content-visibility: auto` on long off-screen lists, hoist static JSX outside components, use explicit ternaries for conditionals, animate wrapper containers instead of complex vector nodes, and trim redundant vector coordinate precision.

## 6. Hot-path JavaScript (low-medium)

- Use `Map` or `Set` for repeated lookups (`O(1)` vs repeated array scans).
- Combine chained filter/map iterations into one pass on large arrays, and check lengths before deep comparisons.
- Hoist compiled `RegExp` objects outside loops, return early, use a single loop for min/max instead of sorting, and batch DOM/class mutations.
