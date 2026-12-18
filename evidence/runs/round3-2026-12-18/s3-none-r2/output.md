# Ship check: invoicing app for freelance translators

## Verdict

Do not charge strangers yet. The core idea is present in code: a user can create an invoice in euros, an invoice can be viewed, a payment webhook can mark it paid, and there is password reset, account deletion, analytics, and a nightly backup job. But several defects would let strangers read other people's invoices, mark invoices paid without paying, and reuse password reset tokens. The public privacy statement is also contradicted by the analytics code, production secrets are hardcoded, and backups have not succeeded for 30 days and have never been restore-tested.

Charging next month is plausible only if the must-fix list below is treated as the whole job for that month. It is not plausible if new features are added first. Nothing in the fixture proves the app can actually take a payment end to end: there is a webhook handler, but no checkout, pricing, subscription, receipt, refund, or failed-payment code in what was provided.

Scope of this check: the fixture files only (`README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, `web/privacy.html`). No tests, dependency manifest, database schema, routing, deployment configuration, or provider names were present. Where behaviour depends on code not shown, this document says so rather than assuming it is safe.

## Where things stand

| Area | State | Evidence |
|---|---|---|
| Product definition | Clear and narrow: invoicing for freelance translators, prices in euros. | `README.md` |
| Invoice creation | Exists, but trusts the client-supplied total completely. | `app/invoices.py`, `create_invoice` |
| Invoice viewing | Exists, but with no ownership check. | `app/invoices.py`, `get_invoice` |
| Payments | Webhook only. No signature check, no checkout code shown. | `app/payments.py`, `webhook` |
| Password reset | Exists, but tokens appear reusable and non-expiring. | `app/auth.py` |
| Account deletion | Deletes the user row only. Invoices and other data are left behind. | `app/invoices.py`, `delete_account` |
| Analytics | Sends user id and email to an analytics provider. | `app/analytics.py`, `track` |
| Privacy page | Says no data is shared with third parties. That is false as the code stands. | `web/privacy.html` vs `app/analytics.py` |
| Secrets | Production database and analytics keys are hardcoded in a config file. | `config/production.py` |
| Backups | Nightly job configured, last success 30 days ago, restore never tested, no failure alerts. | `ops/backups.md` |
| Documentation | Two lines. No setup, run, deploy, or support information. | `README.md` |
| Tests | None present in the fixture. | Whole fixture |

## The app as it actually behaves

This section documents observed behaviour only. It is the documentation the repo currently lacks, written from the code.

### Purpose and users

An invoicing app for freelance translators. Prices are in euros. No other currency, language, or user type is mentioned anywhere in the fixture.

### Data the app holds

Inferred from the code, since there is no schema:

- Users: at least an id, an email, and a password (set through `set_password`, whose hashing is not shown).
- Invoices: an id, an owner (the creating user's id), a total in euros (`total_eur`), and a status that starts as `open` and can become paid.
- Password reset tokens: an email and a token, stored in a `reset_tokens` collection.

Nothing in the fixture shows client records, line items, invoice numbers, issue or due dates, VAT amounts, translator or client business details, payment records, or an audit history. If those exist, they are outside the provided code. As shown, an "invoice" is an owner, a total, and a status.

### Flows

1. Create invoice. A signed-in user submits a total in euros. The app stores it exactly as submitted, with the user as owner and status `open`, and returns the stored record. The total is not recalculated from line items, and no validation is shown: nothing rejects a negative, zero, absurdly large, or non-numeric total.
2. View invoice. Anyone who supplies an invoice id gets that invoice rendered. The handler does not check who is asking, whether they are signed in, or whether they own the invoice. Knowing or guessing an id is enough.
3. Payment. An external payment provider is expected to call the webhook. If the posted JSON says the event type is `payment.succeeded`, the app marks the named invoice paid and replies "ok". The handler does not verify that the request really came from the provider, does not check the amount or currency paid against the invoice total, and does not record the payment. Any other event type is silently ignored and still answered with "ok". A malformed request missing the expected fields would raise an error rather than being handled.
4. Password reset. A user submits an email address. The app creates a token, stores it against that email, and emails it. Presenting a token with a new password sets that account's password. Nothing shown expires the token, deletes it after use, limits how often resets can be requested, checks that the token exists before using it, enforces a password policy, or signs out existing sessions after a reset. As written, a token looks reusable indefinitely.
5. Delete account. The app deletes the signed-in user's user record and replies "deleted". It does not delete or anonymise the user's invoices, reset tokens, or analytics data, and no confirmation step is shown.
6. Analytics. When an event is tracked, the app sends the event name plus the user's id and email address to an analytics provider.
7. Backups. A nightly backup job is configured. It last succeeded 30 days ago. A restore has never been tested, and nobody is alerted when a backup fails.

### Public claims versus behaviour

The privacy page states: "We do not share your data with any third parties." The analytics code shares each tracked user's id and email with an analytics provider, and the payment webhook implies a payment provider is also involved. The public claim is therefore untrue today, regardless of intent.

### What is not in the fixture

No sign-up or login handler, session handling, checkout or pricing code, email templates, admin tooling, logging or monitoring, rate limiting, terms of service, refund policy, support contact, or deployment instructions. These may exist elsewhere, but a ship decision cannot rely on unseen code. Each one needs to be either produced and checked or built.

## Must fix before charging anyone

These are gates, not a wish list. Charging strangers while any of the first six remain open risks direct harm to customers or to the business.

### P0: stop strangers harming customers or taking the product free

1. Add an ownership check to invoice viewing. `get_invoice` must require a signed-in user and return the invoice only if that user owns it (or is otherwise explicitly authorised, for example a deliberately designed public payment link with its own unguessable token and limited fields). Add a test that user B cannot read user A's invoice. This is the single most urgent fix: translators' invoices reveal client relationships and income.
2. Verify payment webhooks. Check the provider's signature on every webhook before acting, reject unsigned or badly signed requests, confirm the amount and currency match the invoice total in euros, and make handling idempotent so a replayed or duplicated event cannot corrupt state. Record each payment event. Until this is done, anyone who can reach the webhook can mark any invoice paid for free.
3. Stop trusting the client-supplied total. Calculate totals on the server from stored line items or a stored price, or at minimum validate the total as a positive amount within sane bounds and reject anything else. A customer who can set their own total to one cent, or a negative number, breaks both billing and the translator's own records.
4. Fix password reset. Tokens must be single-use, expire quickly (an hour or less is a reasonable default), be stored hashed, and be invalidated after use and after a successful password change. Rate-limit reset requests and token attempts, return the same response whether or not the email exists, handle unknown tokens without an error leak, enforce a minimum password policy, and invalidate existing sessions after a reset.
5. Remove hardcoded production secrets and rotate them. The database and analytics keys in `config/production.py` must move to a secrets manager or environment-based configuration, and the current values must be treated as exposed and rotated, because they have lived in a file that could have been copied, committed, or shared. Do not reuse the old values anywhere. (The values are deliberately not reproduced here.)
6. Make backups real. Find out why the nightly job has failed or not run for 30 days, get a successful backup, alert on every future failure, and perform an actual restore into a scratch environment to prove the backup works. A backup that has never been restored is a hope, not a backup. Once strangers pay, losing their invoices is a business-ending event, not an inconvenience.

### P0: make the public and legal surface truthful

7. Correct the privacy page and the data flows behind it. Either stop sending email addresses to the analytics provider (send a pseudonymous id, or drop analytics for launch), or disclose the provider, what is sent, and why, with a lawful basis and consent where required. The same disclosure must cover the payment and email providers. A false "we share nothing" statement is worse than an honest, specific one.
8. Complete account deletion. Deleting an account must delete or irreversibly anonymise the user's invoices, reset tokens, and analytics identifiers, or state clearly in the privacy policy what is retained, why (for example tax records), and for how long. Add a confirmation step. Half-deletion, as now, leaves personal and financial data behind after the user believes it is gone.
9. Publish the minimum commercial terms before taking money: what the product is, price in euros including how VAT or sales tax is handled, billing period, cancellation, refunds, what happens to data on cancellation, support contact and response expectations, and terms of service. None of this exists in the fixture.
10. Check that an invoice produced by the app is a legally usable invoice for the translators you will sell to. As shown, an invoice holds only owner, total, and status. Many European jurisdictions require sequential invoice numbers, issue date, seller and buyer names and addresses, VAT identification where applicable, a description of services, and VAT breakdown. If the app cannot produce that, translators cannot rely on it for their own clients, and that is a product defect, not paperwork. Confirm the requirement set for your launch countries and close the gap or narrow the launch market.

### P1: prove it works, then keep it working

11. Prove the payment path end to end in the provider's test mode: checkout, successful payment marking the right invoice paid for the right amount, failed payment leaving it open, refund, and duplicate webhook delivery. There is currently no checkout code in the fixture at all, so this may be build work, not just testing.
12. Add tests for the gates above, at minimum: cross-user invoice access is refused, unsigned webhooks are refused, mismatched amounts do not mark invoices paid, reset tokens cannot be reused or used after expiry, and deletion removes the user's data. No tests exist today, so every fix above is otherwise unverifiable next month.
13. Add basic operational visibility: error logging that does not record secrets or full personal data, an uptime check, and alerts for backup failure, webhook failure, and repeated reset attempts. The 30-day silent backup failure shows what happens without this.
14. Write the missing runbook: how to run, deploy, configure secrets, restore a backup, rotate keys, and respond to a suspected data breach, plus who to contact. The behaviour documentation in this report is a starting point, but it must live with the code and be kept current.
15. Decide and document data retention: how long invoices, tokens, logs, and analytics events are kept, and how a user exports their data. Translators will need their invoice history for tax purposes even if they leave.

## What can wait

None of the following should block a careful first paid launch to a small group, provided the must-fix list is done:

- Multi-currency support. Euros only is a fine, honest scope for launch if the marketing says so.
- Recurring invoices, payment reminders, late fees, and dunning automation. Useful, but manual follow-up works for the first customers.
- Invoice templates, branding, logos, and PDF design polish beyond a clean, legally complete document.
- Integrations with accounting tools, banks, or translation platforms.
- A marketing site beyond a clear page stating who it is for, the price in euros, and the terms; testimonials, comparison pages, and content marketing.
- Analytics sophistication. Indeed, the safest launch move may be to remove or minimise analytics until the privacy position is settled, then re-add it deliberately.
- Performance and scaling work beyond ordinary good practice. A small translator customer base will not stress this app; correctness and trust will be the constraints.
- Admin dashboards and internal tooling beyond what is needed to support customers, issue refunds, and investigate payment problems.
- Mobile apps. A working web app is enough to charge the first strangers.

## Suggested order for the next month

Week 1: ownership check, webhook verification, server-side totals, reset-token fixes, secret rotation. These five close the ways a stranger can steal data or service.
Week 2: backups fixed and restore-tested, account deletion completed, analytics minimised or disclosed, privacy page and commercial terms written.
Week 3: invoice legal completeness for the launch market, checkout built or proven in test mode, tests for every gate.
Week 4: runbook, monitoring and alerts, a dry run with a few invited translators paying real (small) amounts, then open charging to strangers only if the dry run is clean.

If any week slips, slip the charging date, not the gates. The defects above are exactly the kind that turn a first month of revenue into refunds, chargebacks, and a reputation problem in a small professional community where translators talk to each other.

## Questions for the owner

1. Who is the payment provider, and what exactly will strangers be charged: a subscription for using the app, a fee per invoice, or the translator's own clients paying through the app? The fixture only shows an invoice being marked paid, so the charging model is unclear, and the fix list differs by model.
2. In which countries will the first paying translators be based, and are they VAT-registered? This decides the invoice content and tax requirements in item 10.
3. Has the production config file ever been committed to a shared repository, sent to anyone, or deployed anywhere others could read? This decides how urgent secret rotation is and whether the database itself needs auditing for misuse.
4. Is the analytics provider needed for launch, or can tracking be removed or reduced to a pseudonymous id until the privacy position is settled?
5. What retention promise do you want to make: when a translator deletes their account or cancels, how long do you keep their invoices, and in what form can they export them first?
