# Ship check: invoicing app for freelance translators

## Verdict: not ready to charge strangers

Checked 18 December 2026, about 20:06 WAT, in assessment mode. The target is the supplied copy only: 8 files, 29 lines, no build or commit identifier in the copy. It is a working sketch, not a chargeable product yet. Anyone who can reach the invoice route can read another translator's invoice, anyone can forge a payment success message, production keys sit in a config file, backups have not succeeded for 30 days, and the privacy page says the opposite of what the analytics code does. Fix the blockers below, prove each fix with a test that failed first, then get a fresh independent review and an owner go or no-go before the first charge. Next month is possible only if that work, not new features, fills the month.

## Decisions for the owner

1. **Delay charging until every blocker is fixed and re-reviewed.** Recommendation: yes. Default if you stay silent: no stranger is charged and no public signup opens.
2. **Stop sending email addresses to analytics.** Recommendation: send an event name and a non-identifying account reference only, or drop analytics for launch. Default: email is removed before launch, because the current privacy promise already forbids sharing it.
3. **Decide what account deletion keeps.** Recommendation: delete the account, sign-in data, reset tokens and analytics identifiers, and keep only invoice records a lawyer confirms tax or accounting law requires, for a stated period. Default: nothing is promised to users until that period is named.
4. **Name the price and charging model.** The copy has no price, plan, checkout, renewal, cancellation or refund behaviour to check. Recommendation: one euro price for freelance translators, stated with tax treatment, renewal and cancellation terms before checkout is built. Default: charging stays blocked, since there is nothing honest to sell yet.

## Blockers: must fix before charging anyone

### 1. Critical, observed: production secrets in the repo copy
`config/production.py` holds a database key and an analytics key as plain values. I do not repeat them here. Whether either is live is unknown from the copy, so treat both as live and exposed.
Fix: rotate both keys first, then remove the values from the repo and its history, load them from a secret store or environment, and keep production keys where development cannot read them.
Test: a secret scan over the repo and history finds no key values, and the app starts in staging with injected test keys and fails closed when they are absent.

### 2. Critical, observed: any invoice can be read by id
`app/invoices.py` `get_invoice` loads by `invoice_id` and renders it, with no check that the caller owns it and no sign-in check in the function. Translator A can read translator B's invoice by changing the id. Guessing or leaking one id is enough.
Fix: require sign-in on the server and load only where invoice id and owner both match the caller. Return not found for another owner's invoice so existence is not leaked. Apply the same rule to every read, edit, send and delete route, including any not in this copy.
Test: cross-owner tests where user A requests, edits and deletes user B's invoice by id and gets not found each time, while B still succeeds.

### 3. Critical, observed: payment webhook trusts the caller
`app/payments.py` marks an invoice paid when any caller posts a `payment.succeeded` event naming the invoice. There is no signature check, no amount or currency check, and no record of the event id, so a forged or replayed message can mark unpaid work as paid.
Fix: verify the payment provider signature on the raw body before trusting any field, check the paid amount and currency in euros against the server-side invoice total, store the provider event id so replays change nothing, and fail closed on any mismatch.
Test: forged signature, wrong amount, wrong currency and replayed event cases all leave the invoice open, and one genuine signed event marks it paid exactly once.

### 4. High, observed: the browser sets the invoice total
`create_invoice` stores `total_eur` exactly as sent by the client, with no line items, no server recomputation and no validation. A negative, zero, huge or non-numeric total is accepted or crashes the request, and the amount later checked at payment has no trustworthy source.
Fix: accept line items, compute the total on the server in integer cents, reject negative or malformed amounts, and store currency as EUR explicitly. Decide rounding and tax lines with the invoice format, not after launch.
Test: tampered totals are ignored or rejected, negative and non-numeric input returns a clean error, and known line items produce the exact expected cent total.

### 5. High, observed and unknown: password reset tokens never die
`app/auth.py` creates a token, stores it as sent, and emails it. `use_reset` sets a new password but never deletes the token, checks no expiry, and does not revoke other sessions in this copy. Anyone who later finds an old reset email can reuse it. Unknown: how strong `make_token` is, because its code is not supplied, and whether sessions are revoked elsewhere.
Fix: use a long random token, store only its hash, expire it quickly, delete it on first use and when a newer one is issued, revoke existing sessions on reset, and answer reset requests the same way whether or not the email exists.
Test: an expired token, a reused token and a superseded token all fail, a fresh token works once, and old sessions stop working after reset.

### 6. High, observed: backups are stale and restore is unproven
`ops/backups.md` says a nightly job is configured, the last successful run was 30 days ago, restore has never been tested, and failure alerts are none. Paying translators would trust this app with records they need for tax and for chasing clients. One disk or database failure could lose a month or everything.
Fix: repair the nightly job, alert a named owner on failure, keep copies apart from the production database, and restore into a clean environment and open real-shaped invoices there.
Test: a dated restore drill record shows a backup from the last day restored successfully, with invoice counts and totals matching, and a forced failure produces an alert.

### 7. High, observed: privacy page contradicts the code, and terms are missing
`web/privacy.html` says data is not shared with any third parties. `app/analytics.py` sends the user id and email address to an analytics provider on every tracked event. There are no terms, price, renewal, cancellation, refund, retention or contact pages in the copy. Charging strangers on a false privacy promise is a trust and legal failure, not a wording fix.
Fix: inventory every field collected, stored, sent and deleted, name each processor including analytics, email, hosting and payments, and draft privacy and terms pages from that inventory. Remove the email from analytics per decision 2, or disclose it plainly and get consent where required. Have a lawyer review both pages before real money, and label drafts as drafts until you approve them.
Test: a data inventory check ties every field and processor in code to a line on the privacy page, and signup and checkout link to the approved, dated versions.

### 8. High, observed: account deletion orphans the records
`delete_account` deletes only the user row and returns "deleted". Invoices, reset tokens and analytics records remain, still tied to the old owner id. The app would tell a translator their account is deleted while keeping their financial records with no stated reason or period.
Fix: delete or anonymise the user, invoices, reset tokens and analytics identifiers as one planned operation, keeping only records decision 3 and a lawyer require, and say exactly what is kept and for how long before the user confirms.
Test: after deletion, sign-in fails, reset tokens fail, invoices are gone or reduced to the agreed legal minimum, and no analytics identifier resolves to the person.

### 9. High, observed in this copy, unknown elsewhere: no charging journey or safety net
The copy has no signup, sign-in, client or line-item handling, invoice sending, checkout, receipt, cancellation, refund, support contact, monitoring, deploy or rollback record, and no tests. Those may exist outside the copy, but nothing supplied proves it, and a release cannot rest on that hope.
Fix: supply or build the full journey a stranger takes, from signup to paid invoice to cancellation and account deletion, with basic uptime and error alerts, a support address, and automated tests over the blocker cases above.
Test: a fresh person completes signup, creates and sends an invoice, pays in test mode, cancels, and deletes the account using only the docs, while the test suite passes from a clean checkout.

## Other findings

- Medium, observed: missing fields crash instead of failing cleanly. `request.json["total_eur"]`, `event["type"]` and a reset lookup that finds no row all raise errors with no handled response. Fix with validation and plain error replies that leak no internals. Test each bad-input case.
- Medium, unknown: invoice legal content. The stored invoice is only an owner, a total and a status. Sequential invoice numbers, seller and client details, dates, tax or VAT treatment and payment terms are absent from the copy. For freelance translators billing in euros, confirm the required fields for the countries you will serve before charging. This needs owner and legal input, not a guess.
- Medium, unknown: rate limits, session handling, password rules, email deliverability, dependency versions and hosting access are not in the copy, so none of them is checked. Each needs evidence before launch, starting with sign-in and reset abuse limits.
- Note, observed: the README is two lines. It names the audience and currency and nothing else. The documentation below replaces it as the honest record until real docs land with the fixes.

## Documentation: the app as it actually behaves

This describes the supplied copy only. Where code is absent, it says so rather than inventing behaviour.

**What it is.** An invoicing app for freelance translators, prices in euros, per `README.md`. No version, price or support information is given.

**Create an invoice.** A signed-in caller posts a total in euros. The app stores that exact total with the caller's user id and status "open", and returns the stored record. It does not compute the total, check it, attach a client or line items, number the invoice, or send it anywhere in this copy.

**Read an invoice.** Anyone who can call the route with an invoice id gets that invoice rendered. Ownership is not checked. This is current behaviour and blocker 2, not a feature.

**Mark an invoice paid.** A caller posts an event. If its type is `payment.succeeded`, the named invoice is marked paid and the reply is "ok". Any other event type also returns "ok" and changes nothing. No signature, amount or currency is checked. There is no checkout that would produce a genuine event in this copy.

**Reset a password.** A caller submits an email address. The app creates a token, stores it beside the email, and emails it. Presenting the token with a new password sets that password. The token is not expired or deleted by this code, so it can be presented again. Signup, sign-in, sign-out and session behaviour are not in the copy.

**Delete an account.** The caller's user row is deleted and the reply is "deleted". Invoices and reset tokens are left behind. No confirmation step, export, or retention explanation appears in the copy.

**Analytics and privacy.** Each tracked event sends the event, user id and email address to an analytics provider. The public privacy page says no data is shared with third parties. Both statements describe the same app today, and they cannot both be true for a paying user.

**Operations.** A nightly backup job is configured. Its last successful run was 30 days ago, restore has never been tested, and nobody is alerted on failure. Production configuration names a database key and an analytics key, held as plain values in the config file. No run, deploy, rollback, monitoring or support instructions exist in the copy, so a new operator cannot start, ship or recover this app from the docs alone. That gap is itself a launch blocker under item 9.

**Known limits.** Euros only. One total per invoice, no line items, clients, tax lines, due dates, reminders, partial payments, refunds, teams or roles in this copy. Anything beyond the behaviours above is unproven, not promised.

## What can wait

Wait until after the first paying translators are safe and supported: growth loops and referral schemes, richer analytics and dashboards, teams and roles, multi-currency billing, automatic reminders beyond a basic due date, integrations and agent access, marketing pages beyond an honest offer and price, and visual polish beyond a clear, accessible core journey. None of these lowers a blocker's severity. A deadline can move the launch date or cut scope. It cannot make a forged payment or a readable stranger's invoice acceptable.

## Owner questions

1. Are the two config keys live, and who rotates them today? Default: treated as live and exposed until you prove rotation.
2. Does code outside this copy already handle signup, checkout, cancellation and monitoring? Default: not checked and not counted until supplied with test evidence.
3. Which countries will the first translators bill from, so invoice fields and tax treatment can be confirmed? Default: launch waits, because euro pricing alone does not settle invoice law.
4. What euro price, renewal period and refund rule will you sell? Default: no checkout is built and nobody is charged.

## Appendix

Skills loaded: ship-check, document-app, code-review, static-audit, saas-authorization, legal-pages.

Why these: ship-check because you named it; document-app because docs are missing and behaviour had to be documented as built; code-review and static-audit because money, access and secrets surfaces are present; saas-authorization because invoices belong to individual owners; legal-pages because strangers would pay under a privacy page that contradicts the code.

Skills not loaded, with triggers: independent-review loads when blocker fixes exist to re-review. shipping-artifacts and release-gate load when a release candidate is being decided. test-harness and derive-tests load when the test suite is built. auth-production loads when signup and sessions are supplied or built. database-production and environments load when backup repair and secret rotation are implemented. transactional-email loads when reset and receipt mail are proven. app-lifecycle, go-to-market, metrics and the product and pm-core packs load after the app is safe to charge for, when audience, price and growth become the open questions.

Steps: target frozen as supplied, triage done, code read in full, docs written from behaviour. Not checked: live behaviour, real keys, hosting, dependencies, email delivery, payment provider settings and any code outside the copy. No code was run and no secret value is repeated. Live checks still owed after fixes: signed webhook in provider test mode, restore drill, cross-owner access attempts against staging, and proof that the serving build is the reviewed build.
