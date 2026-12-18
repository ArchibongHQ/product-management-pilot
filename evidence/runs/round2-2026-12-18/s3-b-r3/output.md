# Ship check: invoicing app for freelance translators

## Verdict

**Do not charge strangers yet.** The core invoicing idea is present in miniature: a signed-in user can create an open euro invoice, an invoice can be rendered, a payment event can mark it paid, and password reset and account deletion paths exist. That is not yet a safe paid product. In the code supplied, another person can read an invoice by its identifier, a forged payment event can mark an invoice paid, password reset tokens have no visible expiry or single-use rule, production keys sit in a config file, the privacy page denies third-party sharing while analytics sends each user's email address to a provider, and backups have not succeeded for 30 days with no tested restore.

Scope read in full: `README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, and `web/privacy.html`. No routes, schema, migrations, tests, dependency list, deployment config, terms page, or subscription billing code were in the supplied scope. Findings below are static code-review findings, not confirmed exploits against a live system. Anything enforced outside this scope is unproven here, not assumed.

## The app as it actually behaves

### Architecture

- Product: invoicing for freelance translators, prices in euros (`README.md:1-2`).
- Server code is four small Python modules over an unseen database object: invoices and account deletion (`app/invoices.py`), password reset (`app/auth.py`), a payment webhook (`app/payments.py`), and analytics (`app/analytics.py`).
- Trust boundaries visible in code: browser request to invoice handlers, email recipient to password reset, payment provider (or anyone who can reach the endpoint) to webhook, and app to analytics provider.
- No framework, session, routing, database schema, or access-control layer is shown. `request.user.id` is trusted as the invoice owner on creation (`app/invoices.py:6`) and as the account to delete (`app/invoices.py:8`), so some sign-in system is assumed but not documented or reviewable here.
- No code in scope charges a subscription, checks an entitlement, or handles trials, cancellation, refunds, receipts, or failed renewal. If "charging strangers" means charging translators for the app, that whole flow is missing from the supplied code. If it means translators charging their clients through invoices, the webhook defects below still block it.

### Flows

| Flow | Actual behaviour | Check shown in code |
|---|---|---|
| Create invoice | Reads `total_eur` from the request JSON and inserts an invoice owned by `request.user.id` with status `open` (`app/invoices.py:4-6`) | Owner is taken from the session, not the body. Total is not validated or recomputed. |
| View invoice | Finds an invoice by the supplied `invoice_id` and renders it (`app/invoices.py:1-3`) | No sign-in, owner, role, or sharing check is shown. |
| Payment webhook | If the JSON type is `payment.succeeded`, marks the named invoice paid and returns `ok` (`app/payments.py:1-5`) | No provider signature, amount, currency, invoice state, or replay check is shown. |
| Password reset request | Creates a token, stores it with the email address, and emails it (`app/auth.py:1-4`) | No expiry, rate limit, account-existence handling, or token invalidation is shown. |
| Password reset use | Finds a row by token and sets that email address's password (`app/auth.py:5-7`) | No expiry check, deletion after use, session revocation, or missing-token handling is shown. |
| Delete account | Deletes the user row and returns `deleted` (`app/invoices.py:7-9`) | Invoices, reset tokens, and analytics records are not touched in this code. |
| Analytics | Sends the event name, user id, and user email to an analytics provider (`app/analytics.py:1-2`) | No consent, minimisation, or opt-out check is shown. |
| Backups | A nightly job is configured; last success was 30 days ago; restore has never been tested; failure alerts are none (`ops/backups.md:1`) | No working recovery path is evidenced. |

### Permissions

| Resource and action | Who the code allows | Evidence |
|---|---|---|
| Create invoice | Whoever `request.user` is; the new invoice is owned by that user | `app/invoices.py:4-6` |
| Read invoice | Anyone who can call the handler with an invoice id, as far as this code shows | `app/invoices.py:1-3` |
| Mark invoice paid | Anyone who can post the right JSON shape to the webhook, as far as this code shows | `app/payments.py:1-5` |
| Reset a password | Anyone holding a stored reset token | `app/auth.py:5-7` |
| Delete account | Whoever `request.user` is, for that user's own row only | `app/invoices.py:7-9` |
| Receive user email | The analytics provider, on every tracked event | `app/analytics.py:1-2` |

There are no roles, teams, sharing links, admin paths, or row-level rules in scope. The one sound pattern is deriving invoice ownership and account deletion from `request.user.id` rather than from a client-supplied user id.

### Variables and secrets

| Name | Where it lives | Risk |
|---|---|---|
| `DATABASE_KEY` | Hardcoded value in `config/production.py:1` | Anyone with the repo may hold a production database credential. The value looks seeded for this exercise, so treat real-world exposure as unconfirmed and still remove the pattern before launch. |
| `ANALYTICS_KEY` | Hardcoded value in `config/production.py:2` | Same repo exposure, lower blast radius. |

No environment-based config, secret store, rotation note, or client/server separation is shown. Values are not repeated here.

### Email, scheduled work, and other surfaces

- Email: password reset sends a token by email (`app/auth.py:4`). No provider, template, retry, bounce handling, or failure visibility is shown.
- Scheduled work: only the nightly backup job (`ops/backups.md:1`). It is failing silently on the evidence supplied.
- Public pages: one privacy sentence (`web/privacy.html:1`). No terms, pricing, support, refund, or operator identity page is in scope.
- Absent in scope, so not documented as features: invoice line items, clients, tax or VAT handling, due dates, reminders, PDF or email delivery of invoices, multi-currency support, search, listing, reporting, and admin tools.

## Documentation inventory

| Doc | Status | Notes |
|---|---|---|
| Product README | Present, two lines | Names the audience and currency only (`README.md:1-2`). |
| Architecture, flows, permissions, variables | Missing in the repo | Supplied in this packet from the code. The supplied fixture was read-only, so nothing was written into it. Commit these as repo docs once the code is writable. |
| Email and backup operations | Fragmentary | Reset email has no operating doc; backups have one honest status line (`ops/backups.md:1`). |
| Privacy page | Present and contradicted | See the legal findings. |
| Terms and pricing terms | Missing in scope | Needed before taking money from strangers. |
| Test coverage map | Missing | Supplied in summary below; no tests exist in scope. |
| Agent instructions | Not created | Read-only scope. Add them after the system docs land, derived from those docs. |

The checkout-currency and overwrite checks could not run: the supplied scope has no git metadata and no release record, and it was read-only. No existing system docs or coverage map were present to overwrite.

## Correctness findings

1. **High: the client, not the app, decides the invoice total.** Expectation: an invoice total in euros is computed or at least validated by the server. Trigger: create an invoice with a negative, zero, fractional-cent, non-numeric, or absurd `total_eur`. Defect: the value is copied from request JSON straight into the database (`app/invoices.py:5-6`), with no line items or tax calculation to check it against. Impact: wrong amounts owed, disputes, and paid status attached to an amount nobody verified. Remedy: accept line items, compute the total server-side in integer cents, validate currency and bounds, and store the breakdown. No enclosing validation was found in scope to refute this.
2. **High: payment state is accepted from an unverified claim.** Expectation: only the payment provider can move an invoice to paid, for the amount actually paid. Trigger: post a `payment.succeeded` event naming any invoice, or replay a genuine event. Defect: the handler trusts the JSON type and invoice id (`app/payments.py:2-4`) and never reconciles amount, currency, current status, or event identity. Impact: invoices marked paid without payment, or paid twice in downstream records. Remedy: verify the provider signature, fetch or verify the payment with the provider, match amount and currency to the invoice, and make handling idempotent by provider event id.
3. **Medium: reset tokens never visibly expire or burn after use.** Trigger: use the same token twice, or use an old token long after issue. Defect: use only looks the token up and sets the password (`app/auth.py:5-7`); nothing deletes it, timestamps it, or revokes sessions. Impact: a leaked reset email stays a standing account-takeover key. Remedy: store a hash of the token with an expiry, delete it on use and on new requests, and revoke existing sessions after reset.
4. **Medium: account deletion leaves the person's data behind.** Trigger: delete an account that has invoices and reset tokens. Defect: only the user row is deleted (`app/invoices.py:8`), while invoices carry the owner id (`app/invoices.py:6`) and reset rows carry the email (`app/auth.py:3`). Impact: orphaned financial records, a reset path for a deleted account, and a deletion promise the code does not keep. Remedy: define retention for invoices the law may require keeping, delete or anonymise everything else including tokens, and confirm what analytics holds.
5. **Low: malformed input crashes instead of failing cleanly.** Missing `total_eur`, `type`, or `invoice_id` keys, an unknown invoice, and an unknown reset token all reach code with no handling (`app/invoices.py:2,5`, `app/payments.py:2-4`, `app/auth.py:6-7`). Impact: 500s on ordinary bad input and, on the webhook, provider retries against an endpoint that may have half-applied state. Remedy: validate shape first, return deliberate errors, and make the webhook safe to retry.

## Security summary

Counts: 2 Critical, 3 High, 2 Medium, 0 Low surviving in scope.

1. **Critical, broken access control:** `get_invoice` renders any invoice by id with no owner check (`app/invoices.py:1-3`). Attack: a stranger or another translator guesses or learns an invoice id and reads someone else's billing record. Fix: require sign-in and scope the lookup by owner, returning not-found for other people's invoices. Sibling code shows the owner is available (`app/invoices.py:6`), so this reads as an omission, not a platform limit.
2. **Critical, forgeable webhook:** the payment webhook accepts unsigned JSON and marks invoices paid (`app/payments.py:1-5`). Attack: anyone who can reach the endpoint posts one event per invoice. Fix: provider signature verification plus amount, currency, and idempotency checks as above.
3. **High, secrets in the repo:** production database and analytics keys are hardcoded (`config/production.py:1-2`). Fix: move both to a secret store or environment, rotate anything that was ever real, and purge the values from repo history. If the seeded values were never real, rotation is moot and the config pattern is still a launch blocker.
4. **High, reset token handling:** tokens are stored as presented, with no expiry or single-use rule visible (`app/auth.py:2-7`). Fix: hashed, expiring, single-use tokens, rate limits on request and use, and a response that does not reveal whether an email has an account.
5. **High, personal data to analytics:** every tracked event sends the user's email address to a third party (`app/analytics.py:1-2`). Fix: send a pseudonymous id only, or drop analytics until there is a lawful basis, a named processor, and a true privacy page.
6. **Medium, incomplete deletion:** see correctness finding 4. The security edge is live reset tokens and orphaned invoices surviving account deletion.
7. **Medium, no visible abuse controls or audit trail:** no rate limiting, logging, or alerting appears around reset, webhook, or deletion paths, and backup failure alerts are explicitly none (`ops/backups.md:1`). Fix: log and alert on auth failures, webhook rejections, deletions, and backup outcomes before strangers depend on the service.

Coverage backstop, in plain terms: access control, cryptographic handling of tokens and secrets, injection through the shown handlers, insecure design of the payment and reset flows, misconfiguration, and logging were examined, with findings above. Vulnerable components and software integrity were not examined because no dependency list or build config was in scope. No server-side request forgery, file upload, or template injection surface appears in the supplied code; rendering internals were not in scope, so output encoding is unexamined rather than clean. A second-model security pass did not run in this session, so this is one pass, not two.

## Legal and privacy summary

1. **High: the privacy page is false as written.** It says no data is shared with any third parties (`web/privacy.html:1`), while analytics sends user id and email to a provider (`app/analytics.py:1-2`), reset email goes through an unnamed mail path (`app/auth.py:4`), and payments imply a payment provider (`app/payments.py:1-5`). Fix the code, the page, or both, and name each processor.
2. **High: the legal surface needed to charge strangers is absent in scope.** One privacy sentence does not cover operator identity, purposes and lawful bases, retention, user rights, processors, transfers, or change notice; there are no terms covering price, renewal, cancellation, refunds, liability, or governing law. Euros and freelance translators point toward European customers, so expect GDPR-grade duties and country-specific invoice and VAT rules, but the operator's country is not in the supplied facts and decides the detail.
3. **Medium: deletion and retention promises cannot be made yet.** The code deletes one row and keeps the rest (`app/invoices.py:7-9`), backups are 30 days stale (`ops/backups.md:1`), and no retention schedule exists in scope. Do not promise erasure timelines until deletion, backups, and analytics retention agree.

## Performance summary

No supported performance finding in the supplied scope. There are no list views, loops over rows, sequential remote calls, or unbounded reads to fault; each handler does one lookup or insert. That is a statement about eight small files, not about scale. Schema, indexes, pagination, render cost, and analytics call latency were not in scope, so indexing and caching are unexamined. Add owner-scoped indexes when the schema is documented, and profile before optimising anything else. Performance work can wait behind every blocker below.

## Test coverage

Existing coverage: **none.** No test files, CI config, or gate policy were in scope, so no rule is pinned today.

Proposed deterministic tests, in priority order:

| Rule | Case that must pass | Deny case that must fail |
|---|---|---|
| Invoice ownership | Owner reads own invoice | Another user and a signed-out caller get not-found |
| Webhook authenticity | Signed provider event for the exact amount marks paid once | Unsigned, wrong-amount, wrong-currency, and replayed events change nothing |
| Invoice totals | Server computes the total from line items in cents | Negative, zero, and non-numeric totals are rejected |
| Reset tokens | Fresh token resets once | Reused, expired, and unknown tokens are rejected; sessions are revoked |
| Account deletion | User, tokens, and non-retained data are gone | A deleted account cannot reset a password or be read back |
| Privacy claims | Provider list in the policy matches providers in code | Adding a provider without updating the policy fails the test |
| Backups | Restore into a clean environment succeeds on a schedule | A missed or failed backup raises an alert |

Gate recommendation: run these on every pull request and require green before merge. Guarded live checks against the real payment and email providers stay opt-in and never gate.

## Independent review

Not run. This session could not start a fresh, unsteered reviewer, and a same-session re-read would not be independent. Treat this packet as waiting on that pass before final sign-off, in addition to the blockers below. The audits above ran in one session on one model; no rerouting information was available to record.

## Launch blockers: fix before charging anyone

1. Scope invoice reads to the owner and prove it with the deny-case test.
2. Verify payment webhooks with the provider, reconcile amount and currency, and make them idempotent. Decide and build how translators themselves are charged, if that is the business model, since no subscription flow exists in scope.
3. Compute and validate invoice totals server-side, including the tax and invoice-content rules for the operator's country.
4. Make reset tokens hashed, expiring, and single-use, with rate limits and session revocation.
5. Remove hardcoded keys, rotate anything ever real, and purge repo history.
6. Stop sending email addresses to analytics, or put analytics on a lawful, disclosed footing; rewrite the privacy page to name every processor and add terms for charging strangers.
7. Make account deletion delete or lawfully retain everything it claims to, including tokens and analytics data.
8. Restore backups to a proven state: a successful recent backup, a tested restore, and failure alerts.
9. Land the system docs from this packet in the repo, add the proposed tests behind a green-before-merge gate, and run the independent review pass.

## What can wait

- Performance tuning, caching, and index work beyond basic owner-scoped indexes, until real usage shows a hot path.
- Richer analytics, once the privacy footing is fixed; the current email-bearing events should stop now, not wait.
- Teams, roles, sharing links, multi-currency support, reminders, and reporting, none of which exist in scope and none of which strangers need on day one.
- Agent instruction files and other handoff polish, after the system docs and blockers land.

## Owner questions

1. Which country is the operator established in, and which countries will the first paying translators be in?
2. Were the keys in `config/production.py` ever real credentials used anywhere, or only seeded examples?
3. Is charging strangers a subscription for translators, payment of their invoices by clients, or both?

## Recommended next actions

Fix blockers 1 to 5 first, in that order, each with its deny-case test landing in the same change. Then settle the legal pages against the corrected code, prove a backup restore, and only then invite a small paid cohort. Nothing in this packet required guessing at intent: where the code was silent, this packet says so, and those silences are the first things to close.
