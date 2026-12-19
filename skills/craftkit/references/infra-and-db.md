# Production databases, containers, and orchestration

Harden production databases, container images, orchestration manifests, and deterministic CI checks for high-traffic services. Pair with [security-and-privacy.md](security-and-privacy.md) for trust boundaries and [reliability-and-testing.md](reliability-and-testing.md) for timeouts, retries, and observability.

## 1. Relational databases and migrations

- **Connection pooling**: Never open unbounded direct database connections per request or worker process. Use a pooler or bounded application pool tuned to CPU, memory, and database `max_connections` limits.
- **Non-blocking index management**: Index every foreign key and high-cardinality filter/join column. On live tables, create and drop indexes concurrently (`CONCURRENTLY`) so production writes are not blocked by exclusive table locks.
- **Expand-and-contract migrations**: Never drop or rename active columns/tables in the same deploy as application code changes. Roll out in reversible phases: expand (add nullable column/dual-write) -> backfill in bounded batches -> switch reads -> contract (remove legacy column later).
- **Idempotency and lock safety**: Wrap schema changes in versioned migration files with explicit lock/statement timeouts (`lock_timeout`, `statement_timeout`). Never execute ad-hoc DDL against production.
- **Parameterized queries only**: Bind all runtime parameters; avoid dynamic SQL concatenation and verify query plans (`EXPLAIN ANALYZE`) on high-volume paths to prevent sequential scans and `N+1` queries.

## 2. Container image hardening

- **Multi-stage builds**: Keep compilers, SDKs, dev dependencies, and build caches out of the final runtime stage to shrink attack surface and image size.
- **Minimal pinned bases**: Use minimal base images pinned to exact versions or SHA-256 digests; never rely on mutable `:latest` tags in production builds.
- **Non-root execution**: Create an explicit unprivileged user/group and switch via `USER` before `ENTRYPOINT`/`CMD`.
- **Layer cache order and ignore rules**: Copy dependency manifests before source code to maximize layer reuse. Maintain `.dockerignore` excluding `.git`, `.env`, credentials, build artifacts, and local test data.
- **Graceful shutdown**: Run the server process cleanly as PID 1 (or use a lightweight init) so `SIGTERM` triggers connection draining before exit.

## 3. Orchestration and high availability

- **Availability and disruption**: Run at least multiple replicas for critical stateless services and attach disruption budgets (`PodDisruptionBudget`) and anti-affinity spread rules.
- **Health probes**: Configure distinct `startupProbe`, `readinessProbe`, and `livenessProbe` endpoints with realistic timeouts so unready pods never receive traffic and slow boots do not trigger restart loops.
- **Resource guardrails**: Define explicit CPU and memory `requests` and `limits` on every container spec to prevent noisy-neighbor eviction and OOM cascades.
- **Security contexts**: Disable privilege escalation (`allowPrivilegeEscalation: false`), drop unnecessary Linux capabilities (`ALL`, add back only what is required), run non-root (`runAsNonRoot: true`), and enable read-only root filesystems where feasible.
- **Externalized config and secrets**: Never bake secrets into images or source manifests. Inject configuration through `ConfigMaps` and secrets through external secret managers or sealed secret workflows.

## 4. Deterministic pre-deploy checks

Pair AI review with deterministic local and CI checks appropriate to each stack:

- **Rust**: `cargo clippy -- -D warnings`, `cargo test`, `cargo audit` (advisories), `cargo deny` (licenses/bans when configured).
- **Node/TypeScript**: strict typecheck, linter, unit/integration tests, lockfile audit (`npm audit --omit=dev`).
- **PHP**: static analysis (`phpstan` or equivalent), test suite, `composer audit`.
- **Containers and manifests**: Dockerfile lint (`hadolint`), manifest schema check (`kubeconform`), and vulnerability/misconfig scan (`trivy config` / `trivy fs`).
- **Static security patterns**: run rule-based SAST (`semgrep`) on security-sensitive repositories before release.
