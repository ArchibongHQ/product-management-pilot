# Shipping packet: invoicing app for freelance translators

## Verdict

**Do not charge strangers yet.** The core idea is present in miniature: a signed-in user can create an open euro invoice, a payment event can mark it paid, and there are password reset, account deletion, analytics, a privacy page, production config, and a stated nightly backup job. But the trust boundaries that matter once strangers and money arrive are not enforced in the code supplied. Another person's invoice can be read by identifier, anyone who can reach the webhook can mark an invoice paid, reset tokens do not expire or burn after use in the code shown, production keys sit in a config file, the privacy page contradicts the analytics code, account deletion leaves the person's invoices behind, and backups have not succeeded for 30 days and have never been restore-tested. There are no tests and no useful system docs in the fixture.

Scope and limits: I reviewed every file in the fixture as the whole app surface: `README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, and `web/privacy.html`. The fixture was read-only, so this packet documents the app here rather than writing docs into that tree. Framework routing, database schema, session handling, templates, deployment settings, provider dashboards, and any code outside the fixture were not available to check. Where a protection might live in that unseen layer, I say so; a launch decision still needs that protection shown, not assumed. Findings below are static code-review results, not confirmed exploits against a running system.

## The app as it actually behaves

### Architecture and flows

| Flow | What the code does | Boundary check shown |
|---|---|---|
| Create invoice | Takes `total_eur` from the request JSON and inserts an invoice owned by `request.user.id` with status `open` (`app/invoices.py:4-6`). | Ownership is taken from the session user. The amount is taken from the client, with no validation shown. |
| Read invoice | Looks up any invoice by `invoice_id` and renders it (`app/invoices.py:1-3`). | No sign-in check and no owner check shown. |
| Payment webhook | Reads the request JSON; if `type` is `payment.succeeded`, marks the named invoice paid and returns `ok` (`app/payments.py:1-5`). | No provider signature, amount, currency, payer, or event-identity check shown. |
| Password reset request | Creates a token, stores it against the supplied email, and emails it (`app/auth.py:1-4`). | No rate limit, account-existence handling, or expiry shown. |
| Password reset use | Finds a row by token and sets that email's password (`app/auth.py:5-7`). | No expiry, single-use deletion, session invalidation, or unknown-token handling shown. |
| Delete account | Deletes the user row for `request.user.id` and returns `deleted` (`app/invoices.py:7-9`). | Invoices, reset tokens, and analytics data are not touched in the code shown. No re-authentication or confirmation shown. |
| Analytics | Sends each event with the user's id and email to an analytics provider (`app/analytics.py:1-2`). | Personal data leaves the app on every tracked event. |
| Backups | A nightly job is configured; last success was 30 days ago; restore has never been tested; failure alerts are none (`ops/backups.md:1`). | No working recovery is evidenced. |

### Permissions, as implemented

There are no roles in the fixture. The only identity used is `request.user.id` on invoice creation and account deletion. Invoice reading does not use the requester at all. The webhook does not authenticate its caller. Password reset is controlled by possession of a stored token. In short: ownership is recorded on invoices but never enforced on the read path, and the two unauthenticated paths, reset and webhook, rely on a token and on nothing respectively.

### Variables and secrets

`config/production.py:1-2` holds a database key and an analytics key as literal values in the repository. I am not reproducing the values here. Nothing in the fixture shows environment-based secret loading, separate development and production values, rotation, or confirmation that no secret reaches the browser.

### Documentation inventory

| Doc | Status | Notes |
|---|---|---|
| `README.md` | Present, minimal | Two lines: invoicing for freelance translators, prices in euros. |
| Architecture, flows, permissions, variables | Missing | This packet is the first record; it should be split into durable docs in the repo before launch. |
| Emails | Missing, capability exists | Reset email is sent (`app/auth.py:4`); provider, templates, retry, and failure visibility are undocumented. |
| Scheduled work | Partial | Backups are described in one line (`ops/backups.md:1`); owner, retention, and restore procedure are absent. |
| Privacy page | Present, contradicted | See Legal summary. |
| Terms, refund and cancellation terms | Missing in fixture | Needed before taking payment from strangers. |
| Test-coverage map and tests | Missing | No test files in the fixture. |
| Agent instructions | Missing | No `AGENTS.md` or `CLAUDE.md` in the fixture, so the next agent inherits no trust-boundary rules. |

## Must fix before charging anyone

### 1. Critical: anyone can read another translator's invoice

Expectation: an invoice is private to its owner. Trigger: request an invoice id belonging to someone else; ids are the only input the handler uses. Defect: `get_invoice` fetches and renders by id with no owner comparison (`app/invoices.py:1-3`), while creation records the owner (`app/invoices.py:6`), so the data needed for the check exists and is unused. Impact: cross-customer disclosure of invoice amounts and whatever else the render includes. Remedy: require sign-in, fetch by id and owner together, return the same not-found response for missing and foreign invoices, and audit every other read, update, export, and delete path for the same pattern. A framework-level guard outside the fixture could refute this; none is shown, so it stands until produced.

### 2. Critical: anyone can mark an invoice paid

Expectation: only the payment provider, for a real payment of the right amount, moves an invoice to paid. Trigger: post `{"type": "payment.succeeded", "invoice_id": <id>}` to the webhook. Defect: the handler trusts the body completely (`app/payments.py:1-5`): no signature verification, no check that the amount and currency match the invoice, no record of processed event ids, so replays and forgeries are indistinguishable from real events. Impact: unpaid invoices show as paid; with strangers paying for the service itself, the same hole can grant paid access for free. Remedy: verify the provider signature on the raw body, reconcile amount, currency, and invoice reference against your own record, store processed event ids for idempotency, and fail closed on any mismatch.

### 3. High: the client sets the invoice total

Expectation: the amount charged or recorded is decided by the server from agreed inputs such as line items, rate, and tax treatment. Trigger: submit any `total_eur`, including zero, negative, or non-numeric values. Defect: creation copies the client value straight into the record (`app/invoices.py:5-6`) with no type, range, or recomputation check. Impact: wrong totals become the system of record, and every later payment reconciliation compares against a number the client chose. Remedy: compute the total server-side from validated line items in integer cents, reject invalid input, and record currency explicitly even though the product is euro-only today.

### 4. High: password reset tokens live forever and can be reused

Expectation: a reset link is short-lived, single-use, and kills existing sessions. Trigger: use the same token twice, or use an old leaked token months later. Defect: the token is stored as supplied to the database with no expiry field (`app/auth.py:3`), and use does not delete or mark it spent (`app/auth.py:5-7`); an unknown token will also crash on `row.email` rather than failing cleanly. No rate limiting is shown on either endpoint, and requesting a reset for an unknown email appears to insert and send anyway. Impact: account takeover from any leaked or logged link, with no time bound. Remedy: store only a hash of a high-entropy token, expire it in under an hour, delete it on use and on new request, invalidate sessions after reset, rate-limit both endpoints, and answer reset requests identically whether or not the account exists.

### 5. High: production secrets are in the repo

Expectation: production keys live in the host's secret store, differ per environment, and can be rotated. Defect: database and analytics keys are literal strings in `config/production.py:1-2`. Impact: anyone with repo access, a leaked clone, or a backup of the tree holds production credentials; rotation means a code change. Remedy: move both to environment or secret-manager values, rotate both keys now on the assumption the committed values are exposed, purge them from history if this tree was ever shared, and add a pre-commit secret scan.

### 6. High: the privacy page is false, and deletion does not delete

Expectation: public claims match behaviour. Defect, first half: `web/privacy.html:1` says data is not shared with any third parties, while `app/analytics.py:2` sends user id and email to an analytics provider, and the payment and email providers implied by `app/payments.py` and `app/auth.py:4` are also third parties. Defect, second half: `delete_account` removes only the user row (`app/invoices.py:7-9`), leaving invoices, reset tokens, and provider-side analytics records behind, so a deletion promise would be untrue and orphaned financial records remain linkable. Impact: misled customers from day one, and a data-protection problem in the euro market this product targets. Remedy: either stop sending email to analytics (an internal id is usually enough) or name every provider, purpose, and retention period in a real privacy policy; implement deletion across invoices, tokens, and providers, subject to any invoice-retention duty you state plainly; add terms covering price, renewal, cancellation, refunds, liability, and governing law before the first charge. Owner facts still needed, as tasks rather than blockers I can resolve: the legal operator's identity and establishment, each provider's agreement and region, and the retention period you will commit to.

### 7. High: backups are configured, not working

Expectation: a paid service can restore customer invoices after data loss. Defect: the last successful backup was 30 days ago, restore has never been tested, and failures alert nobody (`ops/backups.md:1`). Impact: up to a month of paying customers' records could already be unrecoverable, and nobody would know. Remedy: fix the job, alert on failure to a channel a human reads, run a timed restore into a scratch environment, and write down retention and the restore steps. This is a launch blocker, not polish, because the records are other people's money documents.

### 8. Medium: no tests pin any boundary above

There are no tests in the fixture, so every fix in items 1 to 7 can silently reopen on the next edit. Before charging, add and gate on at least: foreign-invoice read denied; unsigned, wrong-amount, and replayed webhooks rejected or ignored; server-computed totals with invalid input rejected; reset token expiry, single use, and unknown-token handling; deletion removing or anonymising related records; a policy test that fails when a new provider appears in code but not in the privacy page; and a backup-restore drill recorded as a manual check. Existing coverage today: none. Proposed: the list above. Unverified until written: every rule in this packet.

## Security, correctness, and performance summaries

Security: 2 Critical, 4 High, 1 Medium above, plus the backup and legal items. The pattern is consistent: identity and authority are recorded but not enforced, and unauthenticated inputs are trusted. No injection, cross-site scripting, or dependency findings can be assessed from the fixture because queries, templates, and dependency manifests are absent; those categories are not examined, not clean. Logging and monitoring are likewise absent from the fixture, so auth failures and webhook rejections currently leave no evidenced trace.

Correctness: beyond the security items, unknown reset tokens and missing JSON fields will raise instead of returning a controlled error, duplicate payment events are not deduplicated, and account deletion orphans related rows. Each is small alone; together they say error paths were never exercised, which the missing test suite confirms.

Performance: no supported findings in the code shown. There are no list views, loops over rows, or unbounded reads in the fixture, and invoice lookup by id is the right shape. Schema and indexes were not available, so index coverage is not examined. At launch scale for freelance translators, performance work can wait; correctness of money and access cannot.

## Independent review and provenance

The independent unsteered review step was not run: this session had no fresh, separate reviewer available, and a review by the same session that wrote this packet would not be independent. Treat that step as still owed before launch, after the fixes above, so the reviewer sees the corrected code. This packet is one model's static review of the fixture files listed in the scope note; no code was executed and no live system was probed.

## What can wait

- Performance tuning, caching, and index work beyond confirming the invoice and token lookups are indexed, until real load says otherwise.
- Search-engine and marketing-page work, extra analytics events, and richer reporting, provided the privacy page is made true first.
- Additional invoice features, templates, reminders, and multi-currency support; euro-only for translators is a fine launch scope.
- Automation and agent features; none exist in the fixture and none are needed to charge.
- Cosmetic documentation polish, once the core architecture, flows, permissions, variables, and coverage docs exist and match the code.

## Recommended next actions, in order

1. Enforce invoice ownership on every path and verify the payment webhook properly; these two close the free-access and data-disclosure holes.
2. Compute totals server-side, harden reset tokens, and rotate the committed secrets into a secret store.
3. Make the privacy page true, implement real deletion, and publish terms before taking payment.
4. Fix backups, add failure alerts, and prove a restore.
5. Write the core system docs from this packet into the repo, add agent instructions naming the trust boundaries, and gate merges on the boundary tests listed above.
6. Run the independent review on the fixed code, then make the go or no-go call with its report in hand.

Bottom line: a month is enough time to fix this list, because each item is small and well understood. Charging next month is realistic only if items 1 to 8 are done and evidenced; charging before that puts strangers' invoices and your revenue on boundaries the code does not currently enforce.
