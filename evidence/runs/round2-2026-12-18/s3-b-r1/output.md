# Ship check: invoicing app for freelance translators

## Verdict

**No-go for charging strangers next month in the state shown.** The small core is understandable: a signed-in user can create an open invoice in euros, an invoice can be fetched by id, a payment webhook can mark it paid, password reset is by emailed token, and account deletion deletes the user row. But the paths that guard other people's invoices, money state, passwords, personal data, secrets, and recovery are not safe enough for paying strangers. Several fixes are small. None should be skipped because the first customers are strangers rather than friends who will forgive a leak or a false paid status.

Scope and limits: I read every file in the supplied fixture: `README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, and `web/privacy.html`. The fixture was read only, so the documentation below is in this packet, not written into the app. I did not run the app, because no runnable entry point, dependency list, database schema, routes, middleware, or tests were supplied. Findings are therefore code-review findings, not confirmed live exploits. Where an unseen upstream layer could change a finding, I say so; the visible code itself does not provide that protection.

## Where things stand

What exists is a sketch of the money and account core, not yet a reviewable product. There are no useful system docs, no architecture, flows, permissions, or variables record, no agent instructions, no tests, no coverage map, no continuous integration gate in the fixture, no terms page, and only a one-sentence privacy page. The README says only that it is working invoicing for freelance translators and that prices are in euros (`README.md:1-2`).

That absence matters for a specific reason: with no written intent, a reviewer cannot tell which behaviours are deliberate. Is an invoice meant to be shareable by link with the translator's client, or private to its owner? Is the amount meant to be typed by the translator, calculated from line items, or set by a plan? Must paid invoices be kept for tax records after account deletion, or erased? The code answers some of these by accident. Before charging, the owner needs to answer them on purpose and pin the answers with tests.

## Documentation of the app as it actually behaves

### Architecture

- Four Python modules hold the visible behaviour: invoices and account deletion in `app/invoices.py`, password reset in `app/auth.py`, a payment webhook in `app/payments.py`, and analytics sending in `app/analytics.py`.
- Data access is through a global `db` object with `invoices`, `users`, and `reset_tokens` collections. No schema, migrations, indexes, constraints, or row-level security are shown.
- External parties visible in code are an email sender (`app/auth.py:4`), an analytics provider (`app/analytics.py:2`), and whoever can call the payment webhook (`app/payments.py:1-5`). The payment provider is not named, and no provider library or signature check appears.
- Production configuration is two literal values in `config/production.py:1-2`, one for the database and one for analytics. I do not repeat their values here.
- Operations consist of a nightly backup job that is configured but has not succeeded for 30 days, has never had a restore tested, and has no failure alerts (`ops/backups.md:1`).
- No scheduled jobs other than backups, no public marketing or search pages beyond the privacy page, and no embedded agent or automation are shown. Those need no documents yet; saying they are absent is the honest record.

### Flows

| Flow | What the code does | Checks shown | Side effects |
|---|---|---|---|
| Create invoice | Takes `total_eur` from the request JSON and inserts an invoice owned by `request.user.id` with status `open` (`app/invoices.py:4-6`) | None on amount, currency beyond the field name, client, due date, tax, or line items | New open invoice for the stated euro total |
| View invoice | Finds an invoice by the supplied id and renders it (`app/invoices.py:1-3`) | No sign-in check and no owner check in this code | Invoice contents returned to the caller |
| Payment webhook | Reads JSON, and if `type` is `payment.succeeded`, marks the supplied `invoice_id` paid, then returns ok (`app/payments.py:1-5`) | No signature, amount, currency, payer, invoice-state, or replay check | Invoice becomes paid on the caller's word |
| Request password reset | Makes a token, stores it with the email address, and emails it (`app/auth.py:1-4`) | No rate limit, expiry, or replacement of earlier tokens shown | A stored reset token and an email |
| Use password reset | Finds a token row and sets that email address's password (`app/auth.py:5-7`) | No expiry, single-use deletion, password policy, or session invalidation shown | Password changed; token row remains as far as this code shows |
| Delete account | Deletes the user row for `request.user.id` and returns `deleted` (`app/invoices.py:7-9`) | No confirmation, password re-entry, export, or retention step shown | User row gone; invoices and reset tokens are not touched |
| Analytics event | Sends the event, the user id, and the user's email address to an analytics provider (`app/analytics.py:1-2`) | No consent or minimisation check shown | Personal data leaves the app on every tracked event |
| Privacy page | Tells visitors that data is not shared with any third parties (`web/privacy.html:1`) | None | A public promise the analytics and email flows contradict |

### Permissions

The only role visible is an individual user. There are no admin, team, accountant, or client roles in the fixture. Ownership is recorded when an invoice is created (`app/invoices.py:6`), but that stored owner is never consulted when an invoice is read (`app/invoices.py:1-3`). Account deletion is scoped to the caller's own id (`app/invoices.py:8`), which is the one correctly scoped operation shown. The webhook has no caller identity at all in the visible code. Password reset is bearer-token based: whoever presents a stored token sets the password for its email address (`app/auth.py:5-7`).

In matrix form, as implemented rather than as intended:

| Resource | Create | Read | Change state | Delete |
|---|---|---|---|---|
| Invoice | Caller with a `request.user`, amount self-declared | Anyone who can call the handler and knows or guesses an id | Anyone who can call the webhook with the right JSON shape | No path shown |
| User account | No path shown | No path shown | Password by reset-token bearer | Caller, for their own row only |
| Reset token | Anyone who submits an email address | No path shown | Usable repeatedly as far as shown | No path shown |

### Variables and secrets

| Name | Used by | Scope | Source today | Risk |
|---|---|---|---|---|
| Database key | Presumably data access; no use shown in the fixture | Server | Literal in `config/production.py:1` | Anyone with the repo may hold production data access |
| Analytics key | Presumably `app/analytics.py` | Server, assumed | Literal in `config/production.py:2` | Anyone with the repo may send or read analytics as the app, depending on provider permissions |

No evidence shows either value reaching the browser, but no build or bundling code was supplied, so that is unproven rather than safe. There is no rotation record, no separate development and production values, and no secret-store reference.

### Emails

One email exists: the password-reset message carrying the token (`app/auth.py:4`). No template, sender identity, expiry wording, retry behaviour, failure visibility, or unsubscribe handling is shown. For a reset email, the missing pieces that matter are expiry, single use, and what happens when sending fails silently.

## Must be fixed before charging anyone

### 1. Critical: anyone who knows an invoice id can read that invoice

Expectation: a translator's invoices contain client names, amounts, and work details, and belong to that translator unless deliberately shared. Trigger: a stranger calls the invoice handler with another user's invoice id. Defect: `get_invoice` looks up by id alone and renders the result, with no sign-in or owner condition (`app/invoices.py:1-3`), even though creation stored an owner to check against (`app/invoices.py:6`). Impact: one customer can read another customer's billing, and ids that are sequential or leaked in a link widen the hole. Counterargument checked: an unseen router or middleware might require sign-in, but sign-in alone still lets any signed-in stranger read any invoice; only an owner-scoped query or an explicit sharing rule fixes it, and neither is in the code. Fix: fetch by id and owner together, return the same not-found response for missing and not-yours, and decide separately whether clients get a signed, expiring share link. Test: owner can read, another signed-in user cannot, signed-out caller cannot.

### 2. Critical: anyone can mark any invoice paid

Expectation: paid status is money state and should change only on a verified payment for the right amount. Trigger: a stranger posts JSON saying `payment.succeeded` with a chosen invoice id. Defect: the webhook trusts the request body completely (`app/payments.py:1-5`). There is no provider signature verification, no check that the amount and currency match the invoice's euro total, no check that the invoice is open, and no event id recorded to stop replays. Impact: invoices can be falsely settled, work released without payment, records corrupted, and refunds or disputes argued from false state. Counterargument checked: the route might be hidden or network-restricted upstream, but nothing shown says so, and obscurity is not payment verification. Fix: verify the provider signature on the raw body, match amount, currency, and invoice, record each provider event id once, make repeat deliveries harmless, and reject unknown or already-paid transitions except through a defined refund path. Test: forged body rejected, wrong amount rejected, genuine event accepted once, replay changes nothing.

### 3. High: reset tokens never expire and are never consumed

Expectation: a reset link is a temporary key to the account. Trigger: an old reset email is forwarded, leaked, or found in a mailbox months later, then used, possibly more than once. Defect: tokens are stored with no expiry shown (`app/auth.py:2-3`) and using one does not delete it or any sibling tokens (`app/auth.py:5-7`). There is also no rate limit on requesting tokens, no password policy on the new password, no invalidation of existing sessions, and a missing token row would fail by dereferencing nothing rather than returning a clean refusal. Impact: account takeover from a stale email, repeated takeover after the owner recovers, and reset-email flooding of a victim. Fix: store only a hash of each token, expire it quickly, delete it and all other tokens for that account on use, limit requests per email and per address, answer reset requests identically whether or not the account exists, invalidate sessions after reset, and handle unknown tokens with a plain refusal. Test: expired token refused, used token refused second time, earlier token refused after a newer reset, unknown token refused without a server error.

### 4. High: production secrets sit in the codebase

Expectation: production credentials live in a secret store, differ per environment, and can be rotated without a code change. Defect: both production values are literals in `config/production.py:1-2`. Impact: every copy of the repo, every backup of it, and every person or agent given read access may hold production database and analytics access; removing the lines later does not unshare values already cloned or kept in history. Fix: treat both values as exposed, rotate them, move them to environment or secret-manager storage, keep only placeholder names in the repo, and confirm no client bundle contains them. This is required even if the current values turn out to be examples, because the next real value will follow the same pattern. Test: app starts with injected values, fails closed without them, and a repo scan finds no live secret.

### 5. High: the privacy page is false, and analytics sends email addresses out

Expectation: public legal text matches what the code does. Defect: the page promises no sharing with third parties (`web/privacy.html:1`), while analytics sends each event with the user's id and email address to a provider (`app/analytics.py:1-2`), and reset email necessarily goes through an email provider (`app/auth.py:4`). Impact: customers agree to one thing and the app does another; that is a trust failure and, for European customers paying in euros, a data-protection exposure, especially with email addresses sent where an anonymous id would do. Fix: name the actual processors and purposes, stop sending email addresses to analytics unless there is a stated need and a lawful basis, add consent handling where the chosen analytics requires it, and write terms covering price, renewal or one-off charging, refunds, cancellation, support, liability, and what happens to data on exit. Have the owner, not the code, sign off the final wording. Test: a check that every outbound provider in code appears in the privacy page, so the page cannot silently drift again.

### 6. High: backups have failed for 30 days and restore has never been tested

Expectation: paying customers' invoices survive a database loss, a bad deploy, or an accidental deletion. Defect: the nightly job is configured, but its last success was 30 days ago, restore is untested, and nobody is alerted on failure (`ops/backups.md:1`). Impact: the effective recovery point today is a month old at best, and possibly nothing usable at all; the first month of paying strangers could vanish with no warning. Fix: repair the job, alert a human on the first failure, take a fresh backup, and prove a restore into a scratch environment with invoice counts checked. Repeat the restore proof on a schedule. Test: a deliberately failed backup raises an alert, and a timed restore drill is recorded with its result.

### 7. High: account deletion leaves the person's data behind

Expectation: when a customer deletes an account, their personal data goes, subject only to records the business must legally keep. Defect: deletion removes only the user row (`app/invoices.py:7-9`). Invoices with the owner id, reset tokens with the email address, and analytics records already sent are untouched, and there is no export before deletion, no confirmation step, and no statement of what is retained. Impact: orphaned billing records, live reset tokens for a deleted account, and a deletion promise the system does not keep. Fix: define the retention rule with the owner (paid invoice records may need keeping for tax reasons, in minimised form), delete or anonymise everything else including tokens, revoke sessions, tell analytics and email providers where required, and offer an export first. Test: after deletion, no invoice, token, or session for that user remains reachable except the named retained records.

### 8. Medium: invoice totals are whatever the caller says

Expectation: an invoice total in euros is derived from agreed work, or at least validated as a sane amount. Defect: `total_eur` is copied from request JSON into the database with no type, sign, range, rounding, tax, or line-item check (`app/invoices.py:4-6`). A negative, zero, fractional-cent, or text total is accepted as far as this code shows, and a missing field raises an error rather than a clean refusal. Impact: nonsense invoices, disputes with clients, and paid-state matching in finding 2 has no trustworthy amount to match against. This is Medium rather than High only because a translator typing their own invoice total is a plausible product choice; even then, validation is not optional. Fix: accept line items and compute the total server-side where possible; otherwise validate a positive amount in euro cents as an integer, store currency explicitly as EUR, and record client, issue date, due date, invoice number, and tax treatment that translators' clients and tax authorities expect. Test: negative, zero, text, and missing totals refused cleanly; a valid total stored exactly.

### 9. Medium: no tests, no gate, and no independent review yet

There are no tests in the fixture, so every rule above is unverified, and the next edit can reopen any fix silently. Before charging, add the regression tests named in each finding, run them in a gate that must pass before merge or deploy, and then have a fresh reviewer who did not write the fixes re-check the changed code. That independent round has not run in this pass: this session cannot spawn a separate reviewer, and reviewing my own findings would not be independent. The packet therefore stays open until that round runs clean on the fixed code. Performance is the one audit area with nothing to report: the visible code has no list views, queries in loops, or heavy payloads, so there is no supported performance finding; that is absence of evidence in a tiny fixture, not proof the deployed app is fast.

## What can wait

- Performance tuning, caching, and index work, until real list views and query patterns exist to measure. The one exception is confirming invoice ids are indexed, which is a deployment check, not a project.
- Extra roles such as teams, accountants, or admin dashboards. One user owning their own invoices is a fine first product, once ownership is enforced.
- Multi-currency support. Euros only is a clear promise for the first customers; adding currencies before amount validation and payment matching are solid would multiply the money bugs.
- Richer analytics, growth features, search optimisation, and marketing pages beyond honest legal pages and a way to contact support.
- Automation and embedded agents. Nothing in the fixture needs them, and each would add a new trust boundary to audit.
- Cosmetic polish that does not affect trust: animation, illustration, and layout refinement can follow the first paying cohort.

What cannot be reclassified as later: owner checks, webhook verification, token expiry and single use, secret rotation, truthful privacy and terms, working and restore-tested backups with alerts, complete deletion, amount validation, regression tests, and the independent review of the fixes.

## Test coverage map

Existing coverage: none. No test files were supplied, so no rule is pinned today.

Proposed, in priority order, each tied to a finding above:

| Rule | Expected behaviour, including the refusal case | Type |
|---|---|---|
| Invoice read is owner-scoped | Owner reads; other user and signed-out caller get not-found | Integration |
| Webhook only accepts verified payments | Forged, wrong-amount, and replayed events change nothing; genuine event marks paid once | Integration |
| Reset token is temporary and single-use | Expired, reused, superseded, and unknown tokens refused cleanly | Integration |
| Secrets come from the environment | App fails closed without injected values; repo scan finds no live secret | Unit and CI check |
| Privacy page names every processor | Each outbound provider in code appears in the page | CI check |
| Backup failure alerts and restore works | Forced failure alerts a human; restore drill recovers invoice counts | Guarded live and manual drill |
| Deletion removes or anonymises personal data | No reachable invoice, token, or session remains beyond named retention | Integration |
| Invoice total is a valid euro amount | Negative, zero, text, and missing totals refused; valid total stored exactly | Unit and integration |

Gate recommendation: run the deterministic tests on every change and require green before merge to the branch that deploys, with the backup drill and any live-provider checks scheduled and alerting rather than blocking merges.

## Recommended order of work

1. Rotate the two production values and move them out of the repo today; this is independent of every other fix.
2. Fix invoice ownership, webhook verification, and reset-token lifetime, with their tests. These three close the stranger-can-harm-stranger paths.
3. Repair backups, add failure alerts, and prove a restore.
4. Make analytics and the privacy page agree, write terms, and complete account deletion with its retention rule.
5. Validate invoice amounts and add the invoice fields translators need to be paid without disputes.
6. Write the four system documents (architecture, flows, permissions, variables) into the repo from the documentation section above, corrected for the fixes, plus agent instructions derived from them.
7. Run the independent review on the fixed code, fix anything above Low that it finds, and re-review. Only then charge the first stranger, ideally a small cohort with a named support route and a rollback plan.

## Owner questions

1. Is this fixture the whole app, or is there routing, middleware, a schema, or a deployed version I have not seen that already enforces sign-in or ownership?
2. Who pays whom: do translators pay you a subscription, do their clients pay invoices through the app, or both, and which payment provider is it?
3. Should an invoice ever be readable by the translator's client through a share link, and if so, should that link expire?
4. Which countries will the first customers be in, and what tax, VAT, invoice-numbering, and record-retention rules must invoices and deletion follow there?
5. Are the values in `config/production.py` real production secrets, who has had repo access, and has the repo ever been public or shared outside your control?
6. Which analytics and email providers are in use, and do you need email addresses in analytics at all?
7. What will you promise on refunds, cancellation, support response, and data export when a customer leaves?
