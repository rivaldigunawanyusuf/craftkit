# Signal-Only Code Comments

Comments exist to capture intent and constraints that code syntax alone cannot express. Low-signal comments clutter diffs and go stale while leaving real invariants undocumented.

## 1. Comments to Delete

Remove comments that fit any of these categories:

- **Decorative section banners**: `// ============== HANDLERS ==============` or `# --- helpers ---`
- **Restating the next line**: `// Increment retry count` above `retries += 1`
- **Step-by-step narration**: `// Step 1: Parse JSON`, `// Step 2: Validate fields`
- **Empty ownership/label markers**: `// Main logic`, `// Helper functions`
- **Vague placeholders**: `// TODO: improve later` without an owner, issue ID, or concrete condition
- **Decorative emojis in comments**: `// Fast cache lookup` is fine; never prepend rocket, checkmark, or fire emojis

## 2. Comments to Keep or Write

Keep comments concise (1 to 2 lines, sentence case) when they document non-obvious context:

| Category | Example |
| :--- | :--- |
| **Business invariant** | `// Invoices locked after settlement cannot be voided; issue a credit memo instead.` |
| **Security or trust boundary** | `// Verify signature against raw body bytes before JSON parsing alters key order.` |
| **Concurrency or protocol edge case** | `// Drain buffered stdout before waiting so child processes cannot deadlock on pipe full.` |
| **Performance tradeoff** | `// Linear scan beats a hash map for <= 16 entries due to cache locality.` |
| **External quirk or workaround** | `// Safari returns 0 clientWidth on hidden SVG containers until the next animation frame.` |

## 3. Safe Cleanup Rules

1. **Never alter executable logic**: When tidying comments in existing files, touch only comment lines and blank lines left behind by removed banners.
2. **Preserve docstrings and JSDoc/TSDoc**: Keep public API docstrings, `@param`/`@returns` annotations, license headers, and linter directives (`eslint-disable-next-line`, `type: ignore`) intact unless explicitly asked to update them.
3. **Prefer self-documenting names over inline explanations**: Rename unclear variables (`const d = 86400` -> `const SECONDS_PER_DAY = 86_400`) instead of commenting cryptic identifiers.
