# Systems, app, and game performance

Deliver consistent frame pacing, low memory overhead, and fast cold starts across desktop apps, mobile apps, games, interactive 2D/3D engines, and backend services. For web asset encoding, `<picture>` delivery, crossfade caching, and INP budgeting, read [performance-optimization.md](performance-optimization.md).

## 1. Measure-first engineering

- **Profile before tuning**: Capture real CPU flamegraphs, GPU pass timings, P95/P99 frame-time histograms, heap allocation snapshots, or database `EXPLAIN ANALYZE` plans before rewriting hot code.
- **Track tail latency, not just averages**: A game averaging 60 fps can still feel broken if periodic garbage collection or shader compilation spikes single frames above `40ms`. Watch P99 frame times, cold startup latency, and peak working-set memory.
- **Report real numbers only**: Never estimate speedup ratios, memory savings, or frame rates. State only timings measured directly after the final edit on real builds.

## 2. Frame budgets, GPU work, and zero-stutter updates

- **Frame budgets**: Target `16.67ms` per frame for smooth `60fps` interactivity and `8.33ms` for `120fps` displays across UI, layout, physics, and rendering combined.
- **Avoid per-frame allocations**: Keep hot `update()` and `render()` loops free of temporary object/array creation, closure allocations, boxed primitives, or string concatenation so garbage collectors or allocators never hitch frame pacing. Reuse pre-allocated scratch vectors and object pools for short-lived entities like particles, bullets, audio voices, and UI toast rows.
- **Minimize draw calls and state switches**: Batch static geometry, instance repeated props/foliage, combine small sprites into texture atlases, use GPU-compressed textures (`KTX2`/`Basis`/`ASTC`/`BC7`) rather than raw uncompressed PNG RGBA buffers in VRAM, apply frustum/occlusion culling and level-of-detail (`LOD`) meshes, and limit redundant render-target switches or heavy fragment overdraw.
- **Warm pipelines ahead of first use**: Pre-compile shaders and warm core audio/particle pools during loading screens or idle states rather than stalling mid-gameplay or during a modal reveal.

## 3. Startup speed, memory bounds, and streaming

- **Fast cold start**: Defer heavy optional plugins, analytics SDKs, rich editors, and non-visible screens via lazy initialization so the interactive shell renders promptly.
- **Bounded caches and explicit disposal**: Cap in-memory asset, thumbnail, and query caches with clear LRU or byte limits. Dispose textures, GPU buffers, canvas contexts, file handles, timers, and event subscriptions deterministically when views unmount or levels unload.
- **Stream large payloads**: Stream multi-megabyte media chunks, CSV/JSON datasets, save files, and world chunks incrementally instead of reading entire payloads into RAM at once.
- **Spatial indexing**: Accelerate collision detection, neighbor queries, map viewport lookups, and hit testing with uniform grids, quadtrees, octrees, or BVH structures instead of `O(n^2)` pairwise loops.

## 4. Concurrency, I/O batching, and thermal efficiency

- **Keep UI and render threads unblocked**: Move image decoding, procedural generation, pathfinding, CSV/PDF exports, compression, and heavy parsing off the main thread onto worker threads, compute isolates, or async jobs, using transferable buffers or zero-copy views where supported.
- **Database and API query discipline**: Eliminate `N+1` query loops with batched `IN` lookups, joins, or dataloader queues; enforce cursor pagination over deep offset scans; cover filter/sort predicates with proper indexes; compress responses and pool persistent connections.
- **Thermal and battery stewardship**: Throttle noisy pointer/sensor/resize handlers, debounce high-frequency live searches, reduce tick rates when windows are minimized or occluded, and never spin busy-wait render loops on idle static screens.
