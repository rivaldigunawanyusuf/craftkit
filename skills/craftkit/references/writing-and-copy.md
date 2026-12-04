# Direct Technical Writing & UI Micro-Copy

Clear interfaces and clear documentation rely on direct, verifiable language. Write what the user needs to act on without warm-up filler or exaggerated marketing claims.

## 1. Prose & Documentation Rules

1. **Lead with the decision or fact**: State the outcome, error cause, or instruction in the first sentence. Do not open with generic background the reader already knows.
2. **Use active voice and concrete verbs**:
   - Prefer: "Configure webhook retries in `config.json`."
   - Avoid: "Webhook retry configuration can be managed through the utilization of `config.json`."
3. **Avoid staged run-ups and artificial contrast formulas**:
   - Cut empty openings (`Let us look at...`, `Here is the thing:`, `To be clear,`).
   - Cut canned contrast framing (`It is not just X, it is Y` or dramatic one-line summary slogans at the end of paragraphs).
   - State the concrete capability directly without vague authority references (`Industry experts recommend...`).
4. **Keep headings plain and scannable**:
   - Write plain sentence-case headings (`Database connection pool`, `Retry policy`).
   - Avoid clever two-part metaphor headings (`The silent bottleneck: slow queries`) and generic wrap-up headings (`Final thoughts`, `Key takeaways`).
5. **Standard punctuation**:
   - Use commas, periods, colons, or parentheses to separate clauses instead of em dashes or en dashes.
   - Keep hyphens only in true compound modifiers before nouns (`read-only token`, `server-side check`), and omit them after the noun (`the token is read only`).
6. **Avoid inflated vocabulary**:
   - Replace vague promotional verbs and adjectives with measurable behavior:
     - Instead of "Transform team productivity", write "Cut PR review wait time with automated lint checks."
     - Instead of "Next-generation storage engine", write "Columnar storage with sub-second aggregations."
     - Instead of "Complete end-to-end solution", write "Includes schema validation, migrations, and CLI export."
7. **Match the user's voice when editing existing drafts**:
   - Preserve exact facts, numbers, dates, file paths, code identifiers, and URLs. Tighten wording without inventing claims.

---

## 2. UI Micro-Copy Standards

| UI Element | Standard | Example to Write | Example to Avoid |
| :--- | :--- | :--- | :--- |
| **Primary CTA** | Specific verb + object | `Create workspace`, `Run contrast check` | `Get started`, `Submit`, `Click here` |
| **Secondary CTA** | Clear neutral alternative | `View API docs`, `Cancel` | `Learn more` |
| **Navigation & Auth** | Compact, calm labels | `Sign in`, `Billing` | `Sign in now!` |
| **Search Inputs** | Concise scope hint | `Search invoices or IDs` | `Search anything...` |
| **Metric Deltas** | Number + comparison window | `+14.2% vs last 30d` | `Trending up!` |
| **Empty States** | What is missing + direct next action | `No webhooks configured. Add an endpoint to receive event payloads.` | `Nothing here yet! Create something awesome.` |
| **Error Messages** | Cause + recovery action | `Export failed: CSV exceeds 50,000 rows. Filter by date range and retry.` | `Oops! Something went wrong.` |
| **Headings & Buttons** | No trailing period, no `!`, no emojis | `API tokens` / `Save changes` | `API tokens.` / `Welcome back!` |
