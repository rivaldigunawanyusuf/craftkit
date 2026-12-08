# Software architecture and maintainability

Structure codebases so functional workflows and artistic or interactive features stay easy to extend, debug, test, and delete without brittle side effects.

## 1. Cohesive modules and clean boundaries

- **Separate pure core logic from delivery adapters**: Keep business rules, pricing math, validation schemas, game state transitions, and geometry/layout algorithms in pure framework-free modules, isolated from HTTP frameworks, DOM views, engine scene nodes, and database drivers.
- **High cohesion, low coupling**: Group code around domain capabilities rather than scattering a single feature across a dozen thin pass-through files. Keep interfaces between subsystems narrow and explicit instead of reaching directly into internal fields or global mutable singletons.
- **Single-purpose functions and shallow nesting**: Extract clear helper functions with early returns to eliminate deep nested `if/else` chains. Unify repeated branch logic through lookup tables or shared helpers rather than duplicating blocks across handlers or components.

## 2. Explicit state modeling and invalid-state prevention

- **Model lifecycles with explicit states**: Replace tangled sets of booleans (`isLoading && !isError && hasSaved && !isStale`) with explicit finite state machines or discriminated union types (`{ status: 'idle' | 'loading' | 'ready' | 'error' }`) so impossible combinations cannot compile or execute.
- **Single source of truth**: Derive totals, filtered slices, formatted labels, and permission flags cleanly from canonical state instead of storing synchronized duplicate copies that drift apart.
- **Predictable unidirectional flow**: Dispatch explicit domain events or typed actions cleanly rather than mutating shared reactive objects silently from unrelated background listeners.

## 3. Pragmatic simplicity and evolution

- **Apply YAGNI deliberately**: Build abstractions when real second or third variants prove the shared seam. Premature plugin registries, unused base classes, and speculative dependency containers slow down everyday changes.
- **Explicit error handling**: Never swallow exceptions in silent empty `catch` blocks. Propagate structured typed errors or return explicit result values containing context, while keeping user-facing messages safe and actionable.
- **Idempotency and forward-compatible contracts**: Version external REST/RPC schemas, IPC messages, event logs, and save-game or project files (`schemaVersion: 2`) with explicit upgrade migrations. Give payment webhooks, background jobs, and create/retry endpoints idempotency keys so duplicate delivery never corrupts state, and wrap multi-table schema changes in atomic reversible migrations.
