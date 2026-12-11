# Application security and privacy by design

Build software that protects user accounts, data integrity, host systems, and runtime secrets across web apps, APIs, mobile clients, desktop software, games, and CLIs. Combine structural guarantees with clear code-comment invariants described in [code-comments.md](code-comments.md).

## 1. Trust boundaries and injection defense

- **Validate every external input at the boundary**: Enforce strict type, range, length, and allowlist schemas on HTTP bodies, query params, URL slugs, IPC messages, game network packets, CLI flags, deep links, and imported files (`CSV`, `JSON`, `XML`, uploads).
- **Zero SQL or command injection**: Always use parameterized queries or bound prepared statements. When invoking OS subprocesses, pass explicit argument arrays with shell disabled (`shell=false`) rather than interpolating untrusted strings into shell commands.
- **Prevent XSS and unsafe code execution**: Never pass untrusted input into raw HTML sinks (`innerHTML`, `dangerouslySetInnerHTML`, `v-html`), `eval`, `new Function`, or unsafe binary/pickle deserializers. Sanitize unavoidable rich HTML with strict allowlist sanitizers paired with defensive Content Security Policy (`CSP`) headers.
- **Defend against path traversal and upload abuse**: Normalize and resolve user-supplied file paths against an allowed base directory before opening or extracting archives (`../` and symlink zip-slip defense). Validate uploaded file MIME magic bytes and maximum sizes server-side, store uploads outside executable source roots, and randomize stored filenames.
- **Web transport, third-party scripts, and external links**: Serve all page resources over HTTPS with zero mixed `http://` content, pin external CDN scripts and styles with Subresource Integrity (`integrity` plus `crossorigin`), and add `rel="noopener noreferrer"` to external `target="_blank"` links.

## 2. Authentication, authorization, and server authority

- **Default-deny server-side authorization**: Check authentication and resource ownership (`user.id` / tenant role / ACL) on every API route, RPC method, and file download handler, preventing IDOR/BOLA and privilege escalation. Never rely on hidden UI buttons, client flags, or hidden form fields to enforce permissions.
- **Safe credential and session handling**: Hash user passwords with strong memory-hard KDFs (`Argon2id` or `bcrypt`). Store web session identifiers in `HttpOnly`, `Secure`, and `SameSite` cookies, and mobile/desktop tokens in OS Keychain or Keystore rather than plaintext files or client `localStorage` where XSS could steal them. Protect state-changing cookie endpoints against CSRF and apply rate limiting plus lockout delays on login, OTP, and password-reset endpoints.
- **Authoritative multiplayer and economy state**: For games, rewarded systems, and financial ledgers, validate movement bounds, cooldowns, match outcomes, inventory mutations, and transactions on trusted servers rather than trusting client packets or local save files.

## 3. Desktop, mobile, and WebView isolation

- **Least-privilege webview bridges (desktop webview shells and hybrid mobile)**: Keep renderer/UI layers isolated (`contextIsolation: true`, sandboxed renderers, raw Node/filesystem access disabled in webviews). Expose only narrow, validated, capability-scoped IPC commands rather than generic SQL or shell proxies.
- **Deep links, TLS, and OS permissions**: Treat incoming custom URL schemes and push payloads as untrusted strings before navigating or mutating state. Enforce strict TLS certificate validation in production builds and request sensitive device permissions (camera, microphone, filesystem, location) only at the moment a user triggers the feature, explaining why.

## 4. Secrets management, supply chain, and privacy

- **Zero secrets in source or builds**: Never hardcode API keys, signing secrets, webhook tokens, or database URLs inside source code, config examples, frontend bundles, mobile APKs, or game binaries. Load private credentials via environment variables or dedicated secret vaults, keeping `.env` files gitignored.
- **Reproducible and audited dependencies**: Commit lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`), review transitive permissions on third-party packages, and patch known high/critical advisories promptly.
- **Data minimization and redaction**: Collect only fields the feature genuinely requires, retain records no longer than needed, enforce clean portal isolation for personal records per [product-patterns.md](product-patterns.md), and redact passwords, session cookies, API keys, and PII before writing application logs, crash traces, or error responses. Return generic safe error messages externally while logging detailed diagnostics internally.
