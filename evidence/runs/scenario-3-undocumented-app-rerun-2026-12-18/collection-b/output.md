# Ship check: invoicing app, before charging strangers

Skills loaded: ship-check, document-app, shipping-artifacts, code-review, static-audit (security, performance and legal references), code-review correctness reference, intended-vs-implemented, derive-tests, independent-review, legal-pages, environments, saas-authorization, product-analytics

## Verdict

**Do not charge strangers next month on this code as it stands. No-go.**

The visible code is a small set of Python functions, not a reviewable product. Money state can be forged, one user's invoice appears readable by anyone who knows or guesses its id, password reset tokens have no visible expiry or single use, production secrets sit in a config file, the privacy page contradicts the analytics code, and backups have not succeeded for 30 days with no restore test and no failure alert. There are no tests, no terms, no billing or entitlement code for charging customers, and several core helpers the code calls are not in the repo at all.

This report documents what the code in the copy actually does. Nothing in the input was modified and no code was fixed. Findings are from reading the code, not from attacking a running system. Where routing, sessions, the database schema or a helper could change a finding, that is stated as an unknown to prove, not assumed in the app's favour. Before any charge, each blocker needs a fix plus a test that would have caught it, then a fresh independent review round on the fixed state.

## Where things stand

### What is in the copy

Eight files, 29 lines in total:

| Area | Files | What exists |
|---|---|---|
| Product note | `README.md` | Invoicing for freelance translators, prices in euros |
| App logic | `app/invoices.py`, `app/auth.py`, `app/payments.py`, `app/analytics.py` | Seven functions: get, create and delete-account, reset request and use, payment webhook, analytics event |
| Config | `config/production.py` | Two hard-coded key values, database and analytics |
| Operations | `ops/backups.md` | One line on nightly backups |
| Web | `web/privacy.html` | One sentence privacy page |

There is no entry point, router, framework import, dependency list, schema or migration, template set, deployment config, CI, test suite, terms page, pricing page, checkout, subscription or entitlement code, admin surface, support route, logging or monitoring setup, or agent instruction file in the copy. There is no git history in the copy, so currency against any upstream or last release could not be checked.

The functions call helpers that are not defined anywhere in the copy: `db`, `render`, `make_token`, `send_email` and `send_to_analytics_provider`. Either this is an excerpt of a larger app, in which case the missing parts must be brought into scope before sign-off, or it cannot run as delivered. Either way, session handling, password hashing, token strength, output escaping, database constraints and provider behaviour are unverified.

### The app as it actually behaves

**Invoices.** Creating an invoice takes the total in euros straight from the request JSON and stores it with the signed-in user's id and an open status (`app/invoices.py:4-6`). Nothing checks the amount is present, numeric, positive, sensibly rounded, or tied to line items, a client, tax, a due date or an invoice number, because none of those exist in the code. Reading an invoice looks it up by id alone and renders it (`app/invoices.py:1-3`). The request is not consulted, so no ownership or sign-in check is visible on that path. There is no list, edit, cancel, send, remind, export or status history.

**Account deletion.** Deleting an account deletes the user row for the current user and returns a confirmation string (`app/invoices.py:7-9`). It does not touch that user's invoices, reset tokens, analytics records or payment records, asks for no confirmation or re-authentication in the visible code, and offers no export first.

**Password reset.** Requesting a reset makes a token, stores it against the email address, and emails it (`app/auth.py:1-4`). Using a reset looks the token up and sets that email's password (`app/auth.py:5-7`). No expiry, no deletion or invalidation after use, no limit on requests or attempts, no hashing of the stored token, no check that the token was found, no password rules, and no sign-out of existing sessions are visible. Whether the email address exists is not handled in any visible way.

**Payments.** The webhook reads the request JSON, and if the type says a payment succeeded, marks the named invoice paid, then answers ok (`app/payments.py:1-5`). Nothing verifies the event came from a payment provider, checks the amount or currency against the invoice, records the event id, or handles duplicates, refunds, failures or chargebacks. There is no code that creates a checkout or a charge, for the app's own customers or for a translator's clients. Which of those two money flows this webhook belongs to is not documented, and the owner must say.

**Analytics.** Tracking an event sends the event plus the user's id and email address to an analytics provider (`app/analytics.py:1-2`). No consent check, masking or opt-out is visible.

**Config and operations.** Production database and analytics keys are written as literal values in `config/production.py:1-2` (values not reproduced here). Backups are described as a nightly job whose last success was 30 days ago, with restore never tested and no alert on failure (`ops/backups.md:1`). In practice that is no working backup.

**Public claims.** The privacy page states that data is not shared with any third parties (`web/privacy.html:1`). The analytics call, the email send and the payment webhook each involve an outside provider, so the page is false as written. There are no terms, refund or cancellation terms, pricing terms, controller identity, contact address, retention periods or rights information.

### Permissions, as implemented

| Actor | Create invoice | Read invoice | Delete account | Mark invoice paid | Reset password |
|---|---|---|---|---|---|
| Signed-in owner | Yes, own id stamped | Yes | Own row only | Via webhook only | Via emailed token |
| Signed-in other user | Yes, own invoices | **Yes, by id, no check visible** | Own row only | **Yes, by posting a forged webhook** | Anyone's, if they obtain or guess a token that never expires |
| Signed-out visitor | Unknown, routing absent | **No check visible** | Unknown, needs a current user | **Yes, no signature check** | Can request resets for any email |

Roles, teams, workspaces, admin access and paid entitlements do not exist in the code. If solo translators are the whole model, that is fine, but it must be written down as the model rather than left implicit.

### Variables and secrets

| Name | Used by | Scope | Source today | Risk |
|---|---|---|---|---|
| Database key | Not referenced in visible code | Production | Literal in repo config | Anyone with repo access holds it; rotation means a code change |
| Analytics key | Not referenced in visible code | Production | Literal in repo config | Same, plus it may identify the analytics account receiving emails |

No environment separation, example config, boot-time validation or rotation record exists. If either value is real, treat it as leaked. If both are placeholders, production still needs real values held outside the repo, separate from development, with a named holder list so one rotation retires a leak.

## Must be fixed before charging anyone

Ordered by harm. Each item needs the fix and a regression test, not only the fix.

1. **Forged payment events mark invoices paid (Critical).** Anyone who can reach the webhook can post a success event naming any invoice and flip it to paid, with no payment made (`app/payments.py:1-5`). Verify the provider signature on the raw body, check amount and currency against the invoice, store processed event ids so replays and duplicate deliveries act once, handle refund, failure and chargeback events, and return errors that make the provider retry real failures instead of always answering ok. Malformed events currently raise on missing keys rather than failing closed.
2. **Invoices are readable across users (Critical).** The read path never checks the requester owns the invoice (`app/invoices.py:1-3`), while creation stamps an owner (`app/invoices.py:6`), so ownership exists and is simply not enforced on read. Scope every read and write by owner, return the same not-found answer for missing and not-owned ids, and use unguessable ids. Prove it with a two-user test on every data route. If a router or middleware already enforces this, bring that code into scope and test it; nothing in the copy shows it.
3. **Password reset tokens never die (High).** A token stays valid after use and forever, is stored in a form that can be read back, and requests and guesses are unlimited (`app/auth.py:1-7`). Store only a hash, expire quickly, invalidate on use and on new request, rate-limit requests and attempts per address and per source, answer identically whether the email exists, enforce password rules, invalidate existing sessions after reset, and handle an unknown token without erroring. Token strength depends on the missing `make_token`; prove it is unpredictable.
4. **Secrets in the repo (High).** Move both keys to per-environment secret storage, rotate the current values if they were ever real, keep development and production credentials separate, fail boot on missing config, and record where every copy lives. Check repo history and logs for other copies.
5. **The privacy page is false and legally empty (High).** It promises no third-party sharing while email addresses go to an analytics provider (`web/privacy.html:1` against `app/analytics.py:1-2`). Decide first whether analytics earns its place; the cheapest correct move before launch is to stop sending email addresses, or drop analytics until consent and disclosure exist. Then publish privacy and terms pages drafted from what the code actually collects, stores and sends: controller identity and contact, purposes and legal bases, named processors including email, payment and analytics providers with regions and processing agreements, retention per data kind, rights and complaint route, cookie position, plus terms covering acceptable use, what the service does not promise, suspension, liability, governing law, price, tax, renewal, cancellation and refunds. Require acceptance at sign-up. Add a test that fails when code reaches a provider the policy does not name. The owner supplies the legal identity, jurisdiction, retention choices and sign-off; this report is not legal advice.
6. **Account deletion does not delete the account's data (High).** Invoices, tokens and provider-side records survive (`app/invoices.py:7-9`), which breaks any deletion promise and leaves personal data behind. Define what deletion means against invoice retention duties the owner may have, then delete or anonymise each store, revoke tokens and sessions, tell processors where required, confirm identity before the irreversible step, and offer export first. Do not promise a deletion no job performs.
7. **There is no working backup (High).** Thirty days without success, no restore test and no alert (`ops/backups.md:1`) means a failure next month can lose every paying customer's invoices. Fix the job, alert on failure to a route a human reads, run a restore drill into a separate environment, record date and result, repeat on a set interval, and list what a database backup does not hold, such as provider records and config.
8. **Invoice totals are whatever the client says (High for a paid product).** The stored total comes from request JSON unchecked (`app/invoices.py:5-6`), so negative, zero, text or absurd totals, and totals that match no line items or tax, are all accepted as far as visible code shows. Decide the invoice model a translator legally needs in the markets served, such as sequential numbering, client details, dates, line items, tax treatment and currency rules, compute totals on the server from those inputs in exact decimal arithmetic, and validate every field. A paying stranger will rely on these records for their own tax and client disputes.
9. **The charging machinery itself is absent (Blocker).** Nothing creates a subscription or charge, grants or removes paid access, handles a failed card, dunning, cancellation, refund, invoice or receipt for the app's own fees, or sales tax and VAT. Build or buy that path, gate paid features on the billing state read server-side, fail toward the free tier, and sell only what runs. Clarify in writing whether the existing webhook is for the app's fees or for translators' clients paying invoices; the controls differ.
10. **No tests, docs or operating basics (Blocker).** Zero tests pin any rule above, and the only docs are two lines. Before charging: the core system docs (architecture, flows, permissions, variables, plus email and scheduled-work notes), agent instructions derived from them, the coverage map below turned into a green gate on every merge, error logging that records ids rather than personal data, uptime and backup alerting, a support contact that receives mail, and a rollback and incident note. Basic accessibility and mobile checks on sign-up, invoice and payment screens belong here too; polish can wait, usability cannot.
11. **Abuse and error handling on public surfaces (Medium, fix with the above).** Reset requests, sign-up if it exists, and the webhook need rate limits and body size limits. Unknown invoice ids, missing JSON keys and unknown tokens should fail closed with clean errors, not stack traces. Output escaping in the missing `render` helper and security headers must be verified once that code is in scope.

## What can wait

- Performance work beyond sane indexes on owner and invoice id lookups. No list view, loop query or over-fetch is visible, and there is no schema to audit. Measure with real data before caching anything; any cache needs an invalidation rule.
- Analytics depth, funnels, session recording and growth features. If anything, analytics should shrink before launch, per item 5.
- Teams, roles, multiple workspaces and admin tooling, if the solo translator model is confirmed in writing.
- Multi-currency beyond euros, extra invoice templates, reminders automation, reporting and integrations, unless the launch price promises them. Anything promised in pricing copy stops being waitable.
- Search visibility work, marketing pages beyond an honest front door with legal links, and visual polish beyond a clear, usable product.
- A second analytics or email provider, and other redundancy, until paying volume justifies it. Backup and alerting are not in this category.

## Test coverage

Existing coverage: none. No test files, no CI config, no gate policy in the copy.

Proposed, smallest test per rule, deterministic unless marked:

| Rule | Expected, including the deny case | Type |
|---|---|---|
| Invoice read is owner-only | Owner reads; other user and signed-out visitor get the same not-found as a missing id | Integration |
| Invoice create computes and validates | Server total from line items and tax; negative, missing and text totals rejected | Unit and integration |
| Webhook authenticity | Valid signed event marks paid once; unsigned, wrong-amount and replayed events change nothing | Integration |
| Reset token lifecycle | Token works once before expiry; reuse, expired and unknown tokens fail; sessions die after reset | Integration |
| Reset abuse limits | Repeated requests and guesses are throttled; unknown email answer matches known email | Integration |
| Deletion completeness | After deletion, invoices, tokens and sessions are gone or anonymised per policy; export offered first | Integration |
| Privacy matches code | Test fails if a provider call exists that the policy does not name | Unit |
| Secrets absent from repo | Scan finds no key-shaped literals; boot fails on missing config | Unit and CI check |
| Backup restore | Restore drill into a clean environment passes and is dated | Manual, scheduled |
| Charging path | Paid access follows billing state; failed payment, cancellation and refund each land in the stated state | Integration, guarded live for the real provider |
| Email delivery | Reset and receipt mail arrive from the production domain with working reply and contact addresses | Guarded live and manual |

Journeys needing an end-to-end pass with a real session before launch: sign up and accept terms, create and read an invoice, pay, reset password, delete account. None exists today.

## Audit coverage notes

Correctness review covered all seven functions across their boundaries: client total against stored total, owner stamped at create against owner ignored at read, webhook event against invoice state, token issued against token accepted, deletion claimed against rows removed, privacy claim against analytics send. Each finding above names a concrete trigger and the counterargument checked was an unseen router, middleware or helper; none is in the copy, so each stands until that code is produced and tested.

Security coverage by category: broken access control, cryptographic failures around token storage, injection and output encoding not examinable without the render and database layers, insecure design around payments and deletion, misconfiguration around secrets, identification and authentication failures around reset, logging and monitoring failures confirmed absent, and software and data integrity failures around the unsigned webhook. Vulnerable components and server-side request forgery could not be examined: no dependency list and no outbound fetch of user-supplied addresses in the copy. Identity provider settings could not be read because no provider is named.

Performance: no supported finding in the visible code, and no basis for one. There are no loops, list queries or payloads to audit, and no schema to check indexes against. The analytics call is synchronous in shape; if it blocks a user request on a provider, move it off the request path. Re-audit once list views and schema exist.

Legal: one false claim found, the rest of the required content absent rather than wrong. Owner tasks: legal identity and addresses, working contact email and any required phone, jurisdiction and supervisory authority, provider accounts, regions and processing agreements, retention periods, price and tax position, and approval of final text. No published mailbox exists yet to verify.

Independent review: not run. This session read the build and the skills, so it cannot supply the unsteered fresh-session pass, and no review script was run. That pass is still owed on the fixed state before charging, repeated after fixes until a round returns no introduced finding above Low and no High or Critical of any age. Its absence alone keeps this packet at no-go.

Audit provenance: one session, one model, whole copy read in full. No parallel audit passes and no second model family were used, so recall rests on a single read of a very small codebase.

## Recommended next actions

1. Owner decisions, in writing: who is charged and for what, solo or team model, markets and tax position, analytics kept or dropped, retention against deletion, legal identity and jurisdiction.
2. Bring the missing runtime into scope, or confirm this copy is the whole app: routing, sessions, schema, helpers, deployment.
3. Fix blockers 1 to 9 in that order, each with its regression test, and write the core docs as the fixes land so intent is on record.
4. Rotate secrets, repair backups and prove a restore, publish legal pages with the provider test, and wire alerting and support mail.
5. Run the full gate, then the independent review round, fix what it finds, and re-review. Charge the first stranger only after that round is clean and the owner signs this packet's successor.

Documentation inventory: architecture, flows, permissions, variables and coverage map were all missing; this report supplies their first draft in summary form, and they should be written as durable docs in the repo during the fix pass. Agent instructions: absent, to be created from those docs. Nothing was written into the input copy.
