# General Product Architecture & UX Patterns

Build multi-surface web applications and admin tools around operational clarity, explicit user consent, privacy boundaries, and measurable utility rather than synthetic developer vanity metrics.

## 1. Executive & Admin Dashboards

- **Decision-grade KPIs over synthetic scores**: Lead executive overviews with concrete operational, financial, and engagement indicators (active member/customer count, verified collections or pipeline revenue, pending approval queues, multi-locale copy readiness, metered communication costs, and active inquiries). Omit technical trivia such as synthetic audit scores or CPU/latency gauges from non-engineering executive screens.
- **Actionable queue linking**: Pair every summary metric or "Pending Actions" card with a direct link to the filtered tab or operational screen that resolves it (`Verify pending transfers`, `Review submissions`, `Respond to leads`).
- **Grouped navigation and focused tabs**: Split large admin consoles into clean sidebar groups (`Executive & Operations`, `Programs / Content`, `Public Pages`, `Governance`) and divide multi-step tools within a section into horizontal tabs instead of long single-page forms.

---

## 2. Multi-Portal Separation & Privacy Boundaries

When a platform serves visitors, authenticated members or customers, and internal staff, separate routes while sharing one token system:

| Surface | Primary Responsibility | Access & Visibility Contract |
| :--- | :--- | :--- |
| **Public Site** | Discovery, transparent fees/tiers, intake forms, maintained resource hubs, contact details | Accessible without sign-in; never expose personal records |
| **Self-Service Portal** | Authenticated profile & household/account updates, lifecycle-filtered schedules (`Ongoing`, `Coming Soon`, `Past`), notifications/inbox, digital ID pass, personal data downloads | Default-private records; user controls optional opt-in fields |
| **Admin CMS** | Directory CRUD & CSV bulk import, payment automation & manual verification, communication cost planning, moderated community queues, rich-text page management, audit history | Staff workflows with full confirmation guardrails and audit entries |

- **Privacy by default**: Keep residential addresses, phone numbers, family/dependent details, and sensitive assistance notes hidden from public routes and other portal users.
- **Opt-in internal coordination**: If a platform captures optional industry, sector, or interest fields for human-coordinated introductions, state clearly whether the metadata is visible to peers or reserved for internal staff coordinators.
- **Role-appropriate portal menus**: Keep the portal navigation focused on self-service items the user directly acts on (home summary, `Ongoing` / `Coming Soon` / `Past` program schedule with RSVP, digital card, inbox/announcements, profile) rather than manual networking workflows better handled offline by staff.

---

## 3. Confirmation Guardrails & Safe Mutations

Prevent accidental one-click mutations across both user portals and admin consoles:

- **Require confirmation before consequential actions**: Gate sign-out, record deletion, demo data reset, event reservation and cancellation, reward/voucher redemption, payment/invoice verification, subscription renewal, publishing user-submitted entries, and dispatching broadcast campaigns behind an accessible `<dialog>` confirmation modal.
- **Eliminate native browser popups**: Never call `window.alert()`, `window.confirm()`, or `window.prompt()`. Use native modal dialogs and live toast notifications (`aria-live="polite"`) for non-blocking feedback.
- **Safe default focus and stacking**: Set `autoFocus` on `Cancel` so stray `Enter` presses do not execute actions. Render `<ConfirmDialog>` after detail `<ModalDialog>` elements in JSX so native `.showModal()` stacks cleanly in the top layer when triggered from inside another dialog.
- **Semantic tones and concrete impact summary**: Use `danger` styling for sign-out, cancellations, and deletions; use `primary` for positive reservations, redemptions, approvals, and verified sends. Summarize the affected record name, count, amount, or schedule date in the description before the user confirms.

---

## 4. Data Portability, Curated Hubs & Operational Calculators

- **Multi-format personal and table exports**: Provide real client or server exports in `.xlsx` (spreadsheet), `.pdf`, and `.csv` for both admin directories and signed-in users downloading their own profile records. Pair admin directories with validated CSV bulk import and row preview counts for legacy spreadsheet handover.
- **Maintained knowledge hubs and glossaries**: Upgrade static link pages into dual-view hubs supporting both a filterable **Card Library** and an indexed **A-Z Living Glossary**, complete with region/topic/type/city filters, `Last Verified` dates, reviewer attribution, downloadable handbook exports, and a community "Suggest Entry or Update" submission workflow routed through an admin moderation queue.
- **Metered hit and budget calculators**: Whenever a platform triggers paid per-hit channels (messaging templates, transactional emails, SMS, webhook dispatches), include an interactive calculator estimating monthly and annual costs from volume, unit rates, and active recipient counts.
- **Authoritative source grounding**: When modernizing an organization's existing web presence, align fees, account details, office addresses, phone numbers, history dates, sponsors, and leadership lists strictly with verified organizational sources rather than placeholder fiction, and label illustrative sample data clearly during pre-handover demos.

---

## 5. Theme Parity, Structured Editors, Audit Trails & Demo Ergonomics

- **Full Light, Dark, and System theme support**: Wire root color tokens and semantic classes to support explicit Light, Dark, and OS-following System preferences persisted cleanly without theme flash or unreadable form inputs.
- **Structured content management**: Give non-technical editors rich-text WYSIWYG editing controls (headings, bold, lists, links), per-locale tabs when supporting bilingual content, and an immutable activity log recording key creates, approvals, verifications, and dispatches.
- **Frictionless prototype and demo access**: Pre-fill demo credentials with one-click role presets on sign-in pages, and optionally allow direct entry to portal previews using a default sample user while persisting an explicit signed-out flag whenever the user clicks `Sign Out`.

---

## 6. Production-System Completeness & Landing-to-App Funnel

When designing or shipping a full multi-screen SaaS product, benchmark 2 to 3 established reference products in the target domain across four core pillars (scope down to only the requested pillar on narrow feature asks):

1. **Public Acquisition & Landing Funnel**: Connect public positioning (`Hero` + live coded preview), pain-to-solution proof, step-by-step workflow demonstrations, security/compliance assurances, transparent pricing tiers (without hidden essential fees), FAQ, and low-friction sandbox onboarding.
2. **Authentication & Tenant Onboarding**: Provide dedicated Sign In, Account Creation / Sign Up (domain verification and consent notices), and guided first-run Workspace Setup or Sandbox Trial screens instead of dropping users straight into an uncontextualized table.
3. **Complete Core Operational Workflows**: Build a working view for every link exposed in primary navigation (zero dead or placeholder sidebar entries) covering intake, validation/triage, exception handling, and explicit human approval gates.
4. **Governance, RBAC & Auditability**: Include Users & Roles management (least-privilege permissions and 2FA cues), filterable immutable Audit/Activity Logs (recording actors, timestamps, and verification hashes), and Workspace Settings / Integrations.
