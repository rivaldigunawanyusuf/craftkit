# Reliability, testing, and observability

Ensure functional tools, web apps, mobile/desktop clients, games, and services handle real-world failures cleanly without data loss, silent corruption, or unverified claims. Pair automated checks here with UI verification in [visual-audit.md](visual-audit.md) and [accessibility-wcag.md](accessibility-wcag.md).

## 1. Fault tolerance and data safety

- **Bounded timeouts everywhere**: Configure explicit connect and read timeouts on every HTTP request, database query, IPC call, and hardware/network socket so stalled peers never hang worker pools or freeze interactive frames.
- **Safe retries with jitter**: Retry transient timeouts or rate-limit errors only when the operation is idempotent (or carries an idempotency key), using capped exponential backoff with random jitter and an explicit circuit-breaker or max-attempt ceiling.
- **Atomic file saves and crash safety**: Never overwrite critical user documents, local databases, configuration files, or save-game files in place. Write to a sibling temporary file, flush buffers (`fsync`), and perform an atomic rename cleanly so a crash or power cut leaves either the intact previous version or the complete new file.
- **Autosave and undo protection**: On creative canvases, editors, and long forms, protect user effort with debounced local drafts, autosave checkpoints, and clean conflict resolution on reconnect.

## 2. Complete states and graceful recovery

- **Handle all operational states**: Pair `Populated`, `Empty`, `Loading`, and `Error` states on every async workflow with clear user recovery actions (`Retry`, `Save Draft`, `Reset Filter`) and native confirmation dialogs before destructive actions.
- **Top-level error boundaries**: Wrap UI subtrees, route handlers, worker pools, and game simulation loops in explicit error boundaries that isolate faults, preserve unsaved work where possible, and display recovery options instead of blank screens or unhandled process exits.
- **Feature degradation without hard crashes**: When optional telemetry, fonts, analytics, audio hardware, or remote assets fail to load, degrade gracefully to safe defaults rather than blocking core workflows.

## 3. Pragmatic testing pyramid

- **Unit tests for pure domain logic**: Keep deterministic, millisecond-fast unit tests covering edge cases, boundary arithmetic, state-machine transitions, parsers, and formatters.
- **Integration tests at real seams**: Test database queries, migrations, API contracts, authentication/authorization boundaries, and IPC bridges against real or faithful container instances rather than mocking away the contract under test.
- **End-to-end and experiential verification**: Keep focused automated smoke journeys checking login, critical mutations, multi-viewport layout (`phone`, `tablet`, `desktop`), `prefers-reduced-motion: reduce`, Light/Dark modes, and console/network error absence. For games and procedural engines, verify seeded simulation determinism (`seed -> replay -> checksum`), pause/resume stability, and stress tests under entity load.

## 4. Observability and honest verification

- **Structured diagnostic logging**: Log concise structured records (`timestamp`, `level`, `event`, `correlationId`, `durationMs`, safe metadata) while stripping passwords, session tokens, payment fields, and PII.
- **Verify after the final edit**: Run typechecks, unit/integration suites, linters, headless browser audits, or profiling runs only after the last code change. Never report tests or performance benchmarks as passing unless observed with zero hidden skips, relaxed assertions, or stale cached outputs, and explicitly list any environment constraints or unchecked paths.
