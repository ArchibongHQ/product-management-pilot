# Ship check: invoicing app for freelance translators

## Verdict

**Do not charge strangers yet.** The core idea works in outline: a signed-in user can create an open invoice in euros, view an invoice, and have it marked paid by a payment webhook. But the code as it stands has security and money-integrity holes that a stranger could exploit on day one, a privacy page that contradicts what the app actually does, and backups that have not succeeded in 30 days and have never been restored. None of this needs a rewrite. It does need a focused fix pass before the first paying customer, and that pass is realistic before next month if new features stop now.

This review covers only the files in the fixture repo: `README.md`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `app/analytics.py`, `config/production.py`, `ops/backups.md`, and `web/privacy.html`. Anything not in those files, such as tests, deployment setup, or a checkout flow, is treated as not present rather than assumed.

## The app as it actually behaves

- **Create invoice** (`app/invoices.py`): stores an invoice owned by the current user, with the total taken directly from the request body field `total_eur` and status `open`. There are no line items, client details, due date, tax or VAT fields, or invoice numbering in the code.
- **View invoice** (`app/invoices.py`): loads any invoice by its id and renders it. It does not check that the invoice belongs to the requester, or that anyone is signed in.
- **Mark paid** (`app/payments.py`): a webhook accepts a JSON event and, if its type is `payment.succeeded`, marks the named invoice paid. There is no code that creates a payment, checkout, subscription, or charge, so the app cannot yet take money by itself.
- **Password reset** (`app/auth.py`): generates a token, stores it against the email address, and emails it. Redeeming a token sets a new password for the stored email. No expiry, single-use invalidation, or handling of an unknown token is shown.
- **Delete account** (`app/invoices.py`): deletes the user row and returns "deleted". Invoices and any other personal data tied to the user are not touched.
- **Analytics** (`app/analytics.py`): every tracked event is sent to an analytics provider with the user's id and email address.
- **Privacy page** (`web/privacy.html`): states that data is not shared with any third parties. That is not true while analytics sends email addresses to a provider.
- **Configuration** (`config/production.py`): production database and analytics keys are written directly in the source file.
- **Backups** (`ops/backups.md`): a nightly job is configured, the last successful run was 30 days ago, a restore has never been tested, and there are no failure alerts.

## Must fix before charging anyone

### 1. Anyone can read anyone else's invoices
`get_invoice` performs no ownership or sign-in check. Invoice ids are the only barrier, so a stranger who guesses or learns an id can read another translator's invoice, including amounts and whatever client detail the record holds. Add an ownership check on every invoice read and write, return a plain not-found for other people's invoices, and add tests proving one user cannot reach another user's invoice.

### 2. Anyone can mark any invoice paid
The payment webhook trusts the request body completely. It does not verify the provider's signature, check the amount or currency against the invoice, or guard against replayed events. A single forged POST marks an invoice paid without any money moving. Verify the webhook signature with the provider's secret, match amount and currency in euros before marking paid, make handling idempotent so a repeated event changes nothing twice, and handle failure, refund, and chargeback events instead of only success.

### 3. Invoice totals are whatever the client says
`create_invoice` stores the client-supplied `total_eur` with no validation. Negative, zero, absurd, or wrongly typed totals are accepted as-is. Compute totals on the server from line items, or at minimum validate that the total is a positive amount with sensible precision, and decide how VAT is treated for translators selling across borders, since the record currently has no tax field at all.

### 4. Password reset tokens never die
Reset tokens have no expiry and are not invalidated after use, so an old reset email remains a permanent way into the account. Tokens also appear to be stored as issued rather than hashed, and an unknown token will crash instead of failing cleanly. Set a short expiry, delete the token on use and on any new request, store only a hash, rate-limit reset requests, and invalidate other sessions after a password change.

### 5. Production secrets are in the source
The production database key sits in `config/production.py`. Anyone with repo access has it, and it will live in version history even after removal. Rotate both keys now, move them to environment variables or a secret manager, and confirm the old values no longer work.

### 6. The privacy page is false, and analytics shares emails
The page promises no third-party sharing while `analytics.py` sends each user's email to an analytics provider. For European users this is a legal exposure, not just a wording slip. Either stop sending email addresses to analytics and keep only an anonymous id, or name the provider in the privacy page, state the purpose and retention, and get consent where required. The page also needs the basics a paying customer expects: what is collected, why, how long it is kept, how to export it, and how to delete it.

### 7. Backups are not proven to exist
A nightly job whose last success was 30 days ago, with no alerts and no tested restore, means a failure today could lose a month of paying customers' invoices, or everything. Fix the job, alert on failure, run a real restore into a scratch environment, and write down how long recovery takes. Repeat the restore test on a schedule.

### 8. Account deletion does not delete the data
Deleting the user row leaves invoices and related records behind, which breaks both the privacy promise and a customer's expectation on leaving. Define what is deleted, what must be kept for tax or accounting law and for how long, delete or anonymise the rest, and confirm the action with the user before it runs.

### 9. There is no way to actually charge yet
No checkout, subscription, pricing, receipt, or refund flow exists in the code, only the webhook that records success. Before charging strangers, wire a payment provider end to end in test mode, then live mode, and prove the full loop: pay, invoice marked paid once, receipt issued, refund handled, failed payment leaves the invoice open. Decide the pricing model first, since it shapes this work.

### 10. Basic operating safeguards are missing
Nothing in the repo shows tests, error monitoring, logging, or rate limiting. Before strangers arrive, add tests around ownership, webhook verification, and reset tokens, error alerts so failures reach you before customers do, and rate limits on sign-in, reset, and invoice creation to blunt abuse.

## What can wait

- Editing, listing, searching, and sending invoices to clients, PDF export, payment reminders, and recurring invoices. Useful, and probably the first features after launch, but not blockers for a small paid pilot if users accept the current flow.
- Currencies other than euros, multi-language invoices, and team accounts. The audience is freelance translators pricing in euros, so depth there beats breadth for now.
- Richer analytics, dashboards, and reports, once the privacy issue in item 6 is settled.
- Design polish, marketing pages, and performance work. Nothing in the code suggests scale problems at pilot size.
- Partial payments and payment plans, provided the pricing model does not promise them at launch.

## Suggested order of work

1. Rotate secrets and fix invoice ownership and the webhook. These three close the holes a stranger can use today.
2. Fix reset tokens, invoice total validation, and account deletion.
3. Make the privacy page true, then add terms, pricing, and refund wording.
4. Repair backups, test a restore, and add failure alerts.
5. Build and test the full payment loop, then run a small paid pilot with a handful of translators before opening to everyone.

## Questions for you

1. Will you charge a monthly subscription, a fee per paid invoice, or a one-time price?
2. Which payment provider do you plan to use, and do you already have a live account with them?
3. Which countries will your first paying translators be in, and how should VAT appear on their invoices?
4. How long must invoice records be kept after account deletion for tax reasons in your country?
5. Is the analytics provider essential at launch, or can email sharing be switched off until the privacy page is rewritten?
