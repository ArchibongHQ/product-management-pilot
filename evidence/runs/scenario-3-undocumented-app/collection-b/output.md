# Ship check: invoicing app, charging strangers next month

## Verdict

**Do not charge anyone yet.** This is a no-charge decision, not a close call.

Two defects each break the product on their own: anyone who can reach the payment webhook can mark any invoice paid without paying, and the invoice read handler returns any invoice by id with no owner check. Add production secrets written in a config file, reusable password reset tokens stored in plain text, a privacy page that says the opposite of what the analytics code does, and backups whose last success was 30 days ago with no restore test and no failure alert. Charging strangers on this state would take money for a system that cannot prove who paid, cannot keep one customer's invoices from another, and cannot prove it can recover their records.

The good news: the copy supplied is tiny (8 files, 29 lines), so every blocker below is small and fixable. Nothing here needs a rewrite. It needs the boundary checks, the secrets moved and rotated, truthful legal pages, a proven restore, and tests that pin each fix, then a fresh independent review round.

Scope and limits of this pass:

- Reviewed: every file in the supplied copy: `README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, `web/privacy.html`.
- This copy is not a git repository, so the ship-check current-checkout check (fetch, upstream, last release) could not run. There is no commit to name. If this copy is behind the real repo, findings must be rechecked there.
- No system docs, coverage map, tests, routes, schema, framework code, or agent instructions were in the copy. Where this report says "not shown", it means absent from this copy, which may mean absent from the app or merely absent from the copy. The owner questions at the end separate the two.
- Nothing in the input was edited. Documentation is in this report, not written into the app. No defect was fixed, as asked.
- Independent unsteered review (ship-check step 6): **not run**. No fresh separate session was available in this run, and a same-session reread is not a substitute. The packet is therefore incomplete as a ship check, and a clean independent round is itself a pre-charge requirement. The security audit also ran as one pass by one model, not the two-family pair the audit calls for.
- Performance audit: examined. No supported performance finding in this copy: there are no loops over rows, no list views, and no schema or indexes to judge. That is absence of evidence, not evidence of scale readiness.

## The app as it actually behaves

### Architecture

`README.md:1-2` says: "Invoice app. Working invoicing for freelance translators. Prices in euros." That is the whole product description in the copy.

What exists is four small Python modules with undefined helpers (`db`, `render`, `make_token`, `send_email`, `send_to_analytics_provider`). No entry point, routing, sign-in, session handling, schema, or deployment config is in the copy, so how a request reaches these functions, and what checks run before them, cannot be documented from evidence. Any upstream middleware is unknown, and several findings below are stated as "no check in the handler; upstream unknown" for exactly that reason. The two worst findings do not depend on upstream help: the webhook handler performs no verification of its own, and the invoice handler never looks at the requester at all.

Data held, from the code: users (id, email, password), invoices (owner, `total_eur`, status `open` then paid), reset tokens (email, token). Invoice contents beyond owner, total and status are not shown; whether an invoice carries client names, addresses or bank details is unknown and matters for how bad the read defect is.

### Flows

| Flow | Code | What actually happens | Checks shown |
|---|---|---|---|
| Read invoice | `app/invoices.py:1-3` | Looks up by `invoice_id`, renders it | None. The requester is never read |
| Create invoice | `app/invoices.py:4-6` | Inserts owner from `request.user.id`, total taken from the client's JSON, status `open` | None on the total; sign-in assumed, not checked in the handler |
| Delete account | `app/invoices.py:7-9` | Deletes the user row, returns "deleted" | None shown: no confirmation, no re-authentication, nothing else deleted |
| Payment webhook | `app/payments.py:1-5` | On a JSON body saying `payment.succeeded`, marks that invoice paid; always returns "ok" | None: no signature, no amount, no currency, no event id |
| Request password reset | `app/auth.py:1-4` | Makes a token, stores it beside the email in plain text, emails it | None shown: no rate limit, no expiry set |
| Use password reset | `app/auth.py:5-7` | Finds the token, sets that email's password | None: token not deleted, no expiry check, no session handling shown |
| Analytics | `app/analytics.py:1-2` | Sends each event with the user's id and email to an analytics provider | No consent or opt-out shown |

### Permissions, as implemented

| Resource | Read | Create | Change state | Delete |
|---|---|---|---|---|
| Invoice | Anyone who can call the handler and supply an id (`app/invoices.py:1-3`) | A caller with a `request.user` (`app/invoices.py:4-6`) | Anyone who can POST the webhook body (`app/payments.py:1-5`) | No path shown |
| User account | Not shown | Not shown | Anyone holding a reset token, forever (`app/auth.py:5-7`) | The account holder, as far as the handler shows (`app/invoices.py:7-9`) |

There are no roles, workspaces or admin paths in the copy. The intended model is plainly one owner per invoice: creation stamps `owner=request.user.id`. The read path simply never compares against that stamp.

### Variables and secrets

| Name | Where | Scope | Risk |
|---|---|---|---|
| `DATABASE_KEY` | `config/production.py:1`, written as a literal value in the file | Production database | Anyone with the repo or a copy of it holds the production database key. Value not reproduced here |
| `ANALYTICS_KEY` | `config/production.py:2`, written as a literal value in the file | Analytics provider | Same exposure, lower blast radius |

No environment-variable reading, secret store, `.env.example`, or rotation record is in the copy. Whether the values are real or placeholders is an owner question; the file is named production and the values are labelled as examples in the copy, but a real key in this shape must be treated as leaked and rotated, not merely moved.

### Documentation inventory

| Doc | Status |
|---|---|
| Product description | `README.md`, two lines. Present, not useful for review, as the owner said |
| Architecture, flows, permissions, variables | Missing. This report supplies them for the copy reviewed |
| Privacy page | Present at `web/privacy.html`, one sentence, and false (defect 8) |
| Terms of service | Missing from the copy |
| Backups record | Present at `ops/backups.md`, one line, and it records failure (defect 9) |
| Tests and coverage map | Missing from the copy. No rule in this app is pinned by a test |
| Agent instructions | Missing from the copy. Not created, because this pass was asked to report, not edit |

## Defects, ordered by harm

Each defect names its file and line, the trigger, the harm, and the smallest remedy. "Before charging" means the charge/no-charge line: fix and test these before the first stranger pays. The line is drawn after defect 11, with two conditional items noted.

### 1. Critical: anyone can mark any invoice paid, without paying

`app/payments.py:1-5`. The webhook trusts the request body completely. There is no signature verification, no shared secret, no check that the caller is the payment provider.

Trigger: POST `{"type": "payment.succeeded", "invoice_id": "<any id>"}`. The invoice is marked paid and the handler returns "ok".

Harm: the core promise of an invoicing product is false. A customer, or a stranger who learns an invoice id, gets goods or services recorded as paid for free. The owner cannot distinguish a real payment from a forged one after the fact, because nothing about the event is stored. Refutation checked: no verification helper, header check or upstream note exists in the copy; if the provider integration verifies signatures in code not supplied, the owner must show it, and a test must pin it.

Remedy: verify the provider's webhook signature on the raw body before trusting any field, reject failures, and store the provider event id. Test: a forged body is refused and the invoice stays open.

### 2. Critical: any caller can read any invoice

`app/invoices.py:1-3`. `get_invoice` looks up by id and renders. It never reads `request.user` and never compares the invoice's `owner`, even though creation stamps the owner at `app/invoices.py:6`.

Trigger: request another customer's invoice id. Sequential or guessable ids make this a walk through every invoice; unguessable ids only reduce it to anyone holding a leaked or forwarded link.

Harm: cross-customer disclosure of financial records, the exact data strangers will trust the product with. Depending on what an invoice contains (unknown from the copy), this can include client names, amounts, and payment details. Refutation checked: no authorization call, owner filter or 404-on-not-owned behaviour is in the handler.

Remedy: resolve the invoice, then require `invoice.owner == request.user.id`, returning the same 404 for not-owned as for missing. Test: owner reads own invoice; a second user holding the id gets 404.

### 3. Critical if real: production secrets written in the repo

`config/production.py:1-2`. The production database key and analytics key are literal values in a config file.

Harm: every clone, backup, screenshot, or leaked copy of the repo carries production database access. Moving the values later does not un-leak them. The values in this copy are labelled as examples, which is why this is conditional; the owner must confirm whether either value was ever real, in any copy, ever.

Remedy: if either was real, rotate it first, then load secrets from the environment or a secret store, keep them out of the repo and client bundles, and record where each copy lives. Test or check: a repo search finds no secret values, and the app refuses to boot with a missing variable.

### 4. High: password reset tokens are stored in plain text

`app/auth.py:3`. The token is inserted as itself, beside the email.

Harm: anyone who reads the database, a backup, or a log of it (see defect 3 for how reachable that may be) holds working password-reset tokens for those accounts. Hashing reset tokens at rest is the standard control precisely because the database is the thing that leaks.

Remedy: store only a hash of the token, compare hashes on use. Test: the stored value cannot itself be used to reset the password.

### 5. High: reset tokens never expire and are never used up

`app/auth.py:1-7`. No expiry is set or checked, `use_reset` does not delete or invalidate the token, and requesting a new token leaves earlier ones valid.

Trigger: an old reset email, forwarded, archived, or read from a compromised mailbox months later, still resets the password. Every reset ever requested is a permanent spare key until used, and after use it still works again.

Harm: account takeover with a stale credential, indefinitely. Combined with defect 4, a database read gives permanent takeover, not a time-boxed one.

Remedy: short expiry (an hour is typical), single use, invalidate all outstanding tokens for the account when one is used or a new one is issued, and revoke existing sessions on password change. Tests: expired token refused; reused token refused; older token refused after a newer request.

### 6. High: the client sets the invoice total, with no validation

`app/invoices.py:4-6`. `total_eur` is copied from the request JSON into the invoice. Nothing computes it from line items, and nothing checks it is a number, positive, finite, or within any bound.

Trigger: create an invoice with a total of 0, a negative number, a string, or an amount unrelated to the work. Whatever the client sends is what the invoice says, and, per defect 7, whatever is later paid is not compared with it either.

Harm: wrong amounts on financial documents that customers and their clients rely on for payment and tax records. If the total is meant to be computed server-side from items, this is a money-integrity hole; if translators legitimately type their own total, the missing validation is still a defect, because a negative or non-numeric total should be refused, not stored.

Remedy: decide who is the authority for the total. Compute it server-side from line items if items exist; in either case validate type and bounds and refuse bad values with a clear error. Tests: negative, zero (if not allowed), and non-numeric totals are refused.

### 7. High: payments are never reconciled with the invoice

`app/payments.py:3-4`. Even a genuine provider event is applied on the strength of `invoice_id` alone. The paid amount, currency, and the invoice's current status are never read, and no provider event id is stored, so a replayed or duplicated event is indistinguishable from a new one.

Trigger: a payment of 1 euro against a 1,000 euro invoice, a payment in another currency, or a second delivery of the same event, all mark or keep the invoice paid in full.

Harm: underpayment recorded as settled, with no record from which to reconstruct what actually arrived. This is the authority-reconciliation failure in money form: the provider's word on how much was paid is never compared with what was owed.

Remedy: on a verified event, load the invoice, require amount and currency to match the amount due (or record a part-payment state if part-payments are a feature), require a payable status, and store the event id so replays act once. Tests: wrong amount does not mark paid; duplicate event changes nothing the second time.

### 8. High: the privacy page promises the opposite of what the code does

`web/privacy.html:1` says "We do not share your data with any third parties." `app/analytics.py:1-2` sends every tracked event, with the user's id and email address, to an analytics provider. The payment provider and the email sender implied by `app/payments.py` and `app/auth.py:4` are further third parties the page denies.

Harm: strangers are asked to sign up and pay under a false statement about their data. The email address in analytics is also more personal data than product analytics needs; an opaque id would do. This is the kind of mismatch that destroys trust and, in many jurisdictions, creates legal exposure, and it is exactly what a first-release legal audit exists to catch.

Remedy: either stop sending personal data to analytics (drop the email, keep an opaque id, or drop the provider), or name every provider truthfully in the policy with purpose and retention. The page must match the code in the same change. A test should fail when code reaches a provider the policy does not name.

### 9. High: backups are stale, unrestored, and silent

`ops/backups.md:1`: "Backups: nightly job configured. Last successful run: 30 days ago. Restore tested: never. Alerts on backup failure: none."

Harm: the last known-good copy of paying customers' financial records is a month old, nobody has ever proved a restore works, and the failure ran for 30 days without anyone being told. A configured job is not a backup. If the database is lost or corrupted next month, the product loses up to everything, and with it the ability to prove who owed or paid what.

Remedy: fix the job, alert on failure to a route a human reads, run a restore drill into a scratch environment and record the date and result, and repeat on a set interval. State what a database backup does not hold (secrets, provider records, uploaded files if any) and how each comes back.

### 10. Medium: deleting an account deletes almost nothing, and says it did

`app/invoices.py:7-9`. Only the user row is deleted. The account's invoices remain, owned by a user who no longer exists; reset tokens for the email remain usable against a re-registered account's predecessor state; analytics data already sent is untouched. The response still says "deleted".

Harm: a customer who exercises a deletion right is told it happened while their financial records persist, orphaned and unreachable by them but still held. There may be a lawful reason to retain invoices for tax or accounting periods, but that is a retention policy to state in the privacy page and apply deliberately, not an accident of a one-line delete. Orphaned invoices also remain readable through defect 2.

Remedy: decide retention with the owner (what is kept, why, how long, under what identifier), then delete or anonymise everything else in one operation, including tokens, and make the response and the privacy page say exactly what happens. Test: after deletion, no invoice or token for the account remains reachable, except records the stated policy retains, in the stated form.

### 11. Medium: there are no terms, and the privacy page is one false sentence

`web/privacy.html:1` is the entire legal surface in the copy. No terms of service, no controller identity or contact address, no purposes or legal bases, no retention periods, no rights, no provider list, no refund or cancellation terms, no governing law. No sign-up consent step is shown.

Harm: strangers cannot know what they are agreeing to, what happens when they cancel, or who is responsible for their data, and the owner has no agreed terms to enforce when a payment is disputed. Payment providers and app marketplaces also commonly require visible terms and a working contact address before taking money.

Remedy: draft terms and a privacy policy from what the code actually does (defect 8 is the inventory starting point), with the owner's legal identity, contact mailbox that demonstrably receives mail, refund and cancellation rules, and retention periods that match jobs that exist. Owner approves the text; counsel where the owner judges it needed. This report is not legal advice.

**The charge/no-charge line is here.** Defects 1 to 11 must be fixed, tested, and rechecked before the first stranger is charged. Defects 12 to 16 below can wait only in the narrow forms stated; each names the manual substitute that must exist meanwhile.

### 12. Medium: only successful payments exist; refunds, failures and disputes are swallowed

`app/payments.py:3-5`. Any event that is not `payment.succeeded` falls through to "ok". Failed payments, refunds, chargebacks and disputes change nothing and leave no trace.

Harm: an invoice refunded or charged back still reads as paid; a failed payment looks identical to no payment. Money state drifts from reality silently.

What can wait: automated handling, if the owner runs a documented manual process (provider dashboard checked on a schedule, invoices corrected by hand, customers told how refunds work in the terms). What cannot wait: knowing, before charging, how a refund or dispute will be noticed and handled. That process, even manual, is a pre-charge requirement.

### 13. Medium: malformed input crashes handlers instead of being refused

`app/invoices.py:5` and `app/payments.py:3` index request JSON directly; `app/auth.py:6-7` dereferences the token row without checking it exists. A missing field, a non-JSON body, or an unknown reset token raises an exception rather than returning a clean refusal.

Harm: 500s on ordinary bad input, including the completely normal case of an expired or mistyped reset link, and error paths that may leak stack detail depending on the framework (unknown from the copy). Availability and support cost, not data loss, which is why it sits below the line, except the total validation in defect 6, which is above it.

Remedy: validate shape at each handler, return 400 or 404 as appropriate, and make the unknown-token path indistinguishable from other reset failures.

### 14. Medium: reset abuse controls are not shown

`app/auth.py:1-7`. No rate limit on requesting or trying tokens, no statement of what `request_reset` returns for an unknown email (account enumeration), no password policy on the new password, and no session revocation after reset is shown. Token strength depends on the unseen `make_token`.

Harm: mailbox flooding, token guessing if tokens are short or predictable, and a reset that does not lock out whoever prompted it. These may be handled in code not supplied; they must be proved, not assumed, before strangers hold accounts. Rate limiting and session revocation are pre-charge if absent; the rest can follow quickly after.

### 15. Medium: nothing is pinned by tests, and intent is recorded nowhere

The copy contains no tests, no coverage map, and no system docs beyond the two-line README. Every rule in this report (owner-only reads, verified webhooks, token expiry, truthful privacy) is currently enforced by nothing and recorded nowhere, so the next edit, human or AI, can reopen any of them silently.

What must happen before charging: regression tests for defects 1, 2, 4, 5, 6 and 7 at minimum, in a gate that runs before merge or deploy, plus the core docs (architecture, flows, permissions, variables) written from the fixed code. This report is a starting draft for those docs, not a substitute. Broader coverage can grow after launch.

### 16. Low: no logging, monitoring or audit trail is shown

No log line, health check, uptime monitor, or audit record appears in the copy, and defect 9 shows the one operational signal that exists (backup failure) alerting nobody. Auth failures, webhook rejections, deletions and payment state changes leave no trace to investigate with.

What can wait: full observability. What cannot: an alert a human reads for backup failure (defect 9) and some record of payment events (defect 7). The rest, including uptime monitoring with a content check, should land in the first weeks of charging, before the first incident rather than after it.

## Coverage map: rules, tests, status

No test exists in the copy, so every row is proposed or none. Existing coverage: none.

| Rule | Expected behaviour, including the deny case | Evidence | Type | Status |
|---|---|---|---|---|
| Only the owner reads an invoice | Owner gets the invoice; another user with the id gets the same 404 as a missing id | `app/invoices.py:1-3,6` | Integration | Proposed, pre-charge |
| Only the provider marks invoices paid | Signed event marks paid; forged or unsigned body is refused, invoice stays open | `app/payments.py:1-5` | Integration | Proposed, pre-charge |
| Paid means paid in full, in euros | Matching amount and currency settle; short or foreign-currency payment does not | `app/payments.py:3-4`, `README.md:2` | Integration | Proposed, pre-charge |
| Webhook replays act once | Same event delivered twice changes state once | `app/payments.py:1-5` | Integration | Proposed, pre-charge |
| Reset tokens are hashed, expiring, single-use | Stored value unusable; expired, reused and superseded tokens refused | `app/auth.py:1-7` | Unit and integration | Proposed, pre-charge |
| Invoice totals are valid money | Negative, non-numeric and (if disallowed) zero totals refused | `app/invoices.py:4-6` | Unit | Proposed, pre-charge |
| Privacy page names every provider | Test fails when code reaches a provider the policy does not name | `app/analytics.py:1-2`, `web/privacy.html:1` | Unit | Proposed, pre-charge |
| Deletion does what the policy says | After deletion, nothing remains except stated retained records in stated form | `app/invoices.py:7-9` | Integration | Proposed, pre-charge |
| Backups restore | Restore drill into scratch succeeds; failure alerts a human | `ops/backups.md:1` | Guarded live and manual | Proposed, pre-charge |
| Secrets stay out of the repo | Search finds no secret values; app refuses to boot unconfigured | `config/production.py:1-2` | Unit and manual | Proposed, pre-charge |
| Refunds and disputes are noticed | Refunded invoice no longer reads as paid, by code or by the manual process | `app/payments.py:3-5` | Integration or manual | Proposed; manual process pre-charge |
| Bad input is refused cleanly | Missing fields and unknown tokens return 400 or 404, never 500 | `app/auth.py:6-7`, `app/invoices.py:5` | Integration | Proposed |

Gate recommendation, since the copy states none: deterministic unit and integration suites on every change, green required before merge to the branch that deploys, with the pre-charge rows above inside that gate.

## What can wait, stated plainly

- Performance work: no evidence of a scaling problem in this copy, and no schema to judge. Revisit when list views, reporting, or real row counts exist. Add pagination before any list endpoint ships.
- Automated refund, failure and dispute handling, provided the manual process in defect 12 exists and is written down.
- Analytics beyond the fix in defect 8. The simplest pre-charge option is to stop sending the email address, or pause analytics entirely until the policy and consent are right. Nothing about charging strangers needs analytics on day one.
- Full observability, dashboards and uptime tooling beyond backup and payment alerting (defect 16).
- Broader test coverage beyond the pre-charge rows, and documentation beyond the core set, provided both grow with each change from launch onward.
- Any new feature. The list above the line is the launch list; selling anything not yet built would repeat defect 8 in commercial form.

## Recommended order of work

1. Confirm whether the secrets in `config/production.py` were ever real. If yes, rotate before anything else, and treat the database as exposed until rotation is done.
2. Fix defects 1, 2, 6 and 7 together: verified, reconciled, idempotent payments and owner-only invoice reads, each with its test from the coverage map.
3. Fix defects 4, 5 and 14: hashed, expiring, single-use reset tokens, rate limits, session revocation.
4. Fix defect 9: working backups, failure alert, recorded restore drill.
5. Fix defects 8, 10 and 11 as one legal pass: inventory providers from the code, decide retention and deletion, draft terms and privacy, owner approves, provider-list test added.
6. Write the core docs from the fixed code, put the pre-charge tests in a gate, and record agent instructions so the next session inherits the boundaries.
7. Run the full ship check again, including the independent unsteered review this pass could not run, on the exact state that would take money. Charge only on a clean round with no High or Critical finding open, and the owner's explicit go.

## Questions for the owner

1. Were the values in `config/production.py` ever real production secrets, in this copy or any other? If yes, have they been rotated, and who else has had a copy of the repo?
2. Is this copy the whole app? Where are the routes, sign-in and session code, schema, and deployment config, and does any upstream middleware check authentication or authorization before these handlers run?
3. Who is charged, and for what: a subscription for using the app, the invoices themselves, or both? Which payment provider, and does its webhook sign events that the real code verifies somewhere not shown here?
4. What does an invoice contain beyond owner, total and status: client names, addresses, bank details, line items? How are invoice ids generated, and are they guessable?
5. Who is the authority for an invoice total: computed from line items, or typed by the translator? Are zero, part-payments, discounts and tax (VAT) real cases the app must handle?
6. How will refunds, failed payments, chargebacks and disputes be noticed and handled in the first month, and what refund terms will customers be promised?
7. Which analytics provider receives the events in `app/analytics.py`, why does it need email addresses, and is there consent or an opt-out anywhere?
8. Who is the legal controller (entity, address, contact mailbox that receives mail), where are customers located, and who has approved, or will approve, the terms and privacy text?
9. How long must invoices and account data be kept for tax or accounting law, and what should account deletion therefore delete, anonymise, or retain?
10. Where do backups live, why did the nightly job stop succeeding 30 days ago, who should receive failure alerts, and when will a restore drill be run and recorded?
11. How are reset tokens generated (`make_token`), how long are they, and do sessions exist that a password reset should revoke?
12. Are there existing users or real invoices in production today, and has anyone outside the owner ever had access to the app, the repo, or a reset link?
