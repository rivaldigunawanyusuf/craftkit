# Signal-Only Code Comments

Comments exist to capture non-obvious intent and constraints that syntax alone cannot show. Low-signal comments add reading load, drift out of date, and obscure real invariants.

## 1. Comments to Delete

Remove comments matching any of these patterns:

- **Decorative section banners**: `// ============== HANDLERS ==============`, `// --- WORKFLOW ---`, or box-drawn ALL CAPS headers
- **Restating the next line**: `// Increment retry count` above `retries += 1`, or `// User class` above `class User`
- **Step-by-step narration**: `// Step 1: Parse JSON`, `// Step 2: Validate fields`, or line-by-line narration on trivial statements
- **Empty ownership/label markers**: `// Main logic`, `// Core logic`, `// Helper functions`, `// Note: important`
- **Vague placeholders**: `// TODO: improve later` without a concrete task, condition, or owner
- **Signature-echo docs**: JSDoc/docstrings that merely restate parameter names (`@param price The price.`) without explaining constraints, units, or edge cases
- **Closing block end markers**: `} // end if` or `// End processOrder` where standard indentation already closes the scope
- **Decorative emojis in comments**: Never prepend rocket, checkmark, lock, or fire emojis

## 2. Comments to Keep or Write

Keep comments short (1 line, or 2 lines only when the second line carries a separate fact; value is not length) in plain sentence case, at most one note per logical block:

| Category | Example |
| :--- | :--- |
| **Business invariant** | `// Invoices locked after settlement cannot be voided; issue a credit memo instead.` |
| **Security or trust boundary** | `// Verify signature against raw body bytes before JSON parsing alters key order.` |
| **Concurrency or protocol edge case** | `// Drain buffered stdout before waiting so child processes cannot deadlock on pipe full.` |
| **Performance tradeoff** | `// Linear scan beats a hash map for <= 16 entries due to cache locality.` |
| **External quirk or workaround** | `// Browser engine returns 0 clientWidth on hidden SVG containers until the next animation frame.` |

Cut over-explained 4-line historical essays down to the single load-bearing constraint: keep the platform trap, silent failure, or protocol rule and drop version-history chatter.

## 3. Safe Cleanup Rules

1. **Never alter executable logic**: During comment cleanup, modify only comment lines and orphan blank lines; leave code, identifiers, imports, formatting, and control flow untouched.
2. **Preserve meaningful documentation**: Keep API docstrings documenting contracts, invariants, units, side effects, security rules, license headers, and linter directives (`eslint-disable-next-line`, `type: ignore`) intact.
3. **Prefer self-documenting names**: Rename cryptic constants (`const d = 86400` -> `const SECONDS_PER_DAY = 86_400`) instead of adding explanatory inline comments.
