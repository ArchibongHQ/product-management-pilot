# Ship check: invoicing app for freelance translators

## Verdict

Do not charge strangers yet.

The core idea is present in code: a signed-in user can create a euro invoice, view an invoice, delete their user record, request a password reset, and have an invoice marked paid by a payment webhook. But the current code has several faults that would put customer data, invoice records, and payments at risk on day one. These are fixable. Charging next month is realistic only if the must-fix list below is completed and tested first, with no new features added in the meantime.

This review is based only on the eight files supplied. There are no routes, database models, templates, dependency lists, deployment files, or tests in the fixture, so I cannot prove that the app runs end to end, how passwords are stored, how sessions work, or what the screens look like. Anything not in those files is treated below as unproven, not as working.

## The app as it actually behaves

| Area | Actual behaviour in the code |
| --- | --- |
| Purpose | Invoicing for freelance translators, prices in euros. That is the whole of the README. |
| Create invoice | Takes `total_eur` directly from the request body, stores it with the current user as owner and status `open`. The server does not calculate the total from line items, and there is no validation shown for amount, client, due date, tax, invoice number, or currency. |
| View invoice | Looks up an invoice by its ID and renders it. There is no check that the invoice belongs to the person asking. |
| Password reset | Creates a reset token, stores it against an email address, and emails it. Using a token sets a new password for that email. No expiry, no single-use invalidation, and no check for a missing or already used token is shown. |
| Payments | A webhook reads the request body. If the event type says `payment.succeeded`, it marks the named invoice paid. There is no signature check, no amount or currency check, and no protection against the same event being sent twice. |
| Account deletion | Deletes the user row and returns "deleted". The user's invoices are not deleted, anonymised, or exported in the code shown. |
| Analytics | Sends each tracked event to an analytics provider with the user's ID and email address. |
| Privacy page | States: "We do not share your data with any third parties." That contradicts the analytics code. |
| Configuration | Production database and analytics keys are written directly in `config/production.py` in the repo. |
| Backups | A nightly backup job is configured, but the last successful run was 30 days ago, a restore has never been tested, and there are no alerts on failure. |

There is no evidence in the fixture of: sign-up or login screens, email verification, invoice editing or sending, PDF output, client management, VAT handling, payment checkout, refunds, failed-payment handling, terms of service, pricing pages, logging, monitoring, rate limiting, or automated tests.

## Must fix before charging anyone

### 1. Stop other people reading invoices

`get_invoice` returns any invoice to anyone who supplies its ID. With guessable or leaked IDs, one translator could read another translator's client names and amounts. Add an ownership check on every invoice read, update, and download, and add tests proving that user A cannot access user B's invoice. Apply the same check to every other record type before launch.

### 2. Make the payment webhook trustworthy

Right now anyone who can reach the webhook address can send a fake `payment.succeeded` event and mark any invoice paid without paying. Before taking money:

- Verify the payment provider's webhook signature on every event.
- Check the paid amount and currency match the invoice total in euros.
- Make handling idempotent, so a repeated event cannot change state twice or create duplicate records.
- Record the provider event ID and reconcile paid invoices against provider records.
- Handle failed, refunded, and disputed payments, not only success.
- Test with forged, replayed, wrong-amount, and out-of-order events.

### 3. Fix password reset

A reset token that never expires and is not invalidated after use is a permanent back door into the account if an old email leaks. Tokens must be random and unguessable, stored hashed, expire quickly, work once only, and be invalidated when the password changes. Changing a password should also sign out other sessions. The code must handle an unknown or expired token without crashing or changing any password. Rate-limit reset requests so the form cannot be used to spam people or probe which emails have accounts.

### 4. Remove secrets from the repo and rotate them

Production keys sit in plain text in `config/production.py`. Anyone with repo access has them, and removing the file later does not remove them from history. Move secrets to environment variables or a secret manager, rotate both keys now on the assumption they are exposed, purge them from repo history, and add a check that blocks secrets being committed again. Do not reuse the values currently in the file.

### 5. Make backups real

A backup job that last succeeded 30 days ago, has never been restored, and fails silently is not a backup. Before holding paying customers' financial records: fix the job, confirm a fresh successful backup, restore it into a separate environment and check the data is usable, keep backups somewhere separate from the main database, and alert a human the same day a backup fails. Write down how long a restore takes.

### 6. Make the privacy page true

The privacy page says no data is shared with third parties, while analytics sends user IDs and email addresses to an analytics provider. Either stop sending personal data to analytics, or disclose the provider and what is sent. For eurozone freelance translators, expect GDPR duties: a real privacy notice naming processors (hosting, email, payments, analytics), why each is used, how long data is kept, and how a user exercises access, correction, export, and deletion rights. Account deletion must match the promise: deleting only the user row while keeping their invoices indefinitely is neither clean deletion nor a stated retention policy. Decide what is deleted, what is kept for tax or legal reasons, and for how long, then make the code and the notice say the same thing.

### 7. Make invoice totals server-side and records dependable

The client currently supplies the total, so a tampered request can store any amount, including zero or negative values. Calculate totals on the server from line items, validate every field, and decide how VAT is handled for translators selling services across borders, including reverse-charge cases. Give each invoice a unique sequential number, keep an audit trail of status changes, and prevent silent editing of an invoice after it has been sent or paid. Corrections should create a visible record, such as a credit note, not rewrite history. Confirm with an accountant what an invoice must contain in the countries you will sell to.

### 8. Add the basic commercial and safety layer

Before the first stranger pays, you also need:

- Terms of service, pricing, renewal and cancellation terms, and a refund policy that match what the code actually does.
- A working checkout, receipts, and a way to handle chargebacks and failed renewals.
- Email verification, sensible password storage using a standard hashing library, and secure session handling. None of this is visible in the fixture, so prove it exists.
- Rate limiting and basic abuse protection on login, reset, and invoice creation.
- Error logging and uptime monitoring with alerts, so you learn about failures from your tools and not from customers.
- A support contact route and a simple incident plan, including how you would tell customers about a data breach.
- Automated tests for the money and access paths above, run before every deploy, plus a staging environment that is not production.
- Documentation a new maintainer can use: how to run, deploy, back up, restore, and rotate keys. The current README documents none of that.

## What can wait

These are worth doing, but none of them should delay or displace the must-fix list:

- Extra analytics events and dashboards. In fact, sending less data is the safer launch position.
- Multi-currency support. Euros only is a fine launch scope for this audience if the marketing says so plainly.
- Recurring invoices, automatic payment reminders, and late-fee rules.
- Integrations with accounting tools, banks, or translation platforms.
- Team accounts, roles, and multi-user workspaces.
- Custom invoice branding beyond a clean, professional template.
- Reports, charts, and tax summaries beyond what users need to file.
- Performance work and scaling beyond a modest first cohort.
- A mobile app. A reliable web app comes first.

## Suggested order for the next month

Week 1: ownership checks, webhook signature and idempotency, reset token fixes, secret rotation. These close the holes that lose data or money.

Week 2: server-side totals and validation, backup fix plus a tested restore, account deletion and data export behaviour.

Week 3: truthful privacy notice, terms, refund policy, checkout and receipts, monitoring and alerts, tests for every fix above.

Week 4: freeze features. Run a small paid pilot with a handful of translators you can support personally, watch logs daily, and only open to strangers once a full cycle of sign-up, invoice, payment, and deletion has worked without manual repair.

If any must-fix item slips, move the charging date, not the standard. A short delay costs less than refunding strangers and explaining a data leak in your first month.

## Questions for you

1. Which country will you sell from, and have you confirmed your VAT registration and invoicing duties there?
2. Which payment provider will you use, and does your account with them already support subscriptions, refunds, and webhooks?
3. Where is the app hosted, and in which country is customer data stored?
4. How many paying users do you expect in the first month, and will you start with a small pilot group?
5. Who besides you has access to the repo and the production database today?
