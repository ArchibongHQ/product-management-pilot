# Ship-check: invoicing app for freelance translators

## Verdict

**No-go for charging strangers today. Conditional go next month only if every must-fix item below is closed and retested.**

The core idea is present in miniature: a signed-in user can create an invoice in euros, an invoice can be viewed, a payment webhook can mark it paid, and password reset and account deletion exist in some form. That is a working skeleton, not yet a trustworthy paid product.

The blockers are not cosmetic. As written, one person may be able to view another person's invoice, a stranger may be able to fake a payment confirmation, production secrets sit in a config file, the privacy page says the opposite of what the analytics code does, and backups have not succeeded for 30 days with no restore test and no failure alert. Charging strangers means holding their client and income records and taking their money. Those five points break that trust.

This review is based only on the files in the fixture. Where a control is not shown, I treat it as unproven rather than definitely absent from a larger system. Before launch, each unproven point needs evidence, not an assumption.

## Where things stand

### What exists

- A stated niche and currency: freelance translators, prices in euros (`README.md`).
- Invoice creation tied to `request.user.id`, with status starting as `open`.
- Invoice viewing by invoice id.
- A payment webhook that marks an invoice paid on `payment.succeeded`.
- Password reset by emailed token.
- Account deletion of the user row.
- Product analytics events.
- A nightly backup job configured, and a privacy page.

### What is not proven in the fixture

No tests, deployment instructions, architecture notes, support process, terms of service, refund policy, monitoring, error alerting, checkout flow, pricing or subscription logic, invoice numbering rules, PDF or email sending for invoices, client records, line items, tax or VAT handling, due dates, payment reminders, data export, or incident process are shown. Some of those can wait. The trust, money, privacy, and recovery items cannot.

## Documentation: how the app actually behaves

This is the behaviour shown by the code, including the gaps. It is not the behaviour the privacy page or the README implies.

### Invoices: `app/invoices.py`

- `get_invoice(request, invoice_id)` looks up an invoice by id alone and renders it. It does not check that the requester is signed in, owns the invoice, or is the client named on it. Anyone who can reach this route and supply a valid id appears able to view that invoice. This is an insecure direct object reference, often called IDOR.
- `create_invoice(request)` takes `total_eur` directly from the client's JSON and stores it with the current user's id and status `open`. It does not recalculate the total from line items, and it shows no validation for negative, zero, missing, non-numeric, or absurd amounts, no rounding rule, and no check that the amount fits the product's pricing or the translator's agreed fee. There are no line items, client details, invoice number, issue date, due date, VAT treatment, or description in this path.
- `delete_account(request)` deletes the user row and returns `deleted`. It does not show confirmation, password re-entry, cancellation of paid plans, deletion or anonymisation of invoices, reset tokens, analytics data, or backups, or an export before deletion. The response can therefore say deleted while personal and financial records remain elsewhere.

### Payments: `app/payments.py`

- `webhook(request)` trusts the JSON body. If `type` equals `payment.succeeded`, it marks the supplied `invoice_id` as paid and returns `ok`.
- It does not verify a payment-provider signature, check the amount or currency against the invoice total in euros, confirm the invoice exists or is still open, prevent replay of the same event, or handle failed payments, refunds, disputes, or chargebacks. A forged request with the right shape appears sufficient to mark an invoice paid without money moving.
- Nothing in the fixture creates a checkout, charges a card, manages a subscription, issues a receipt for your own fees, or reconciles provider records with your database.

### Authentication: `app/auth.py`

- `request_reset(email)` creates a token, stores it with the email address, and emails it.
- `use_reset(token, new_password)` finds the token and sets that account's password.
- The code shows no token expiry, no deletion after use, no rate limiting, no check that the token row exists before using it, no password-strength rule, and no invalidation of existing sessions after reset. Token strength and storage protection are not shown; the token appears to be stored as supplied rather than as a hash. A leaked or old reset link may therefore remain usable, possibly more than once.

### Analytics and privacy: `app/analytics.py` and `web/privacy.html`

- `track(event, user)` sends the event, the user's id, and the user's email address to an analytics provider.
- The privacy page says: "We do not share your data with any third parties." That statement is false as the code behaves. An analytics provider receiving an email address is a third party receiving personal data.
- The privacy page also does not name the controller, purposes, legal basis, retention periods, subprocessors, user rights, international transfers, cookies, or contact route. For freelance translators who may be in the European Union and invoices priced in euros, that is not a launch-ready privacy notice.

### Configuration and secrets: `config/production.py`

- Production database and analytics keys are written as literal values in a config file. I am not reproducing them here.
- If those values are real, anyone with the repo may have production access. If they are examples, production still needs a proven secret-management route. Either way, launch requires rotation of any real value, removal from the repo and its history where feasible, least-privilege keys, and secrets supplied through the deployment environment or a secret manager.

### Backups and operations: `ops/backups.md`

- A nightly backup job is configured.
- The last successful run was 30 days ago.
- A restore has never been tested.
- There are no alerts on backup failure.
- In plain terms, you do not currently have a proven backup. You have a job that has been failing, or at least not succeeding, for a month without telling anyone. If the database is lost today, the recovery point may be 30 days old or worse, and nobody knows whether restore works at all.

## Must fix before charging anyone

These are launch gates. Close them in this order.

### 1. Stop cross-user invoice access

Require authentication and check ownership, or a valid client-access grant, on every invoice read and write. Return the same response for "does not exist" and "exists but is not yours" so ids cannot be probed.

Proof needed: automated tests showing user A cannot view, edit, delete, download, or mark paid user B's invoice, including by changing the id.

### 2. Make payment confirmation unforgeable and reconcilable

Verify the provider's webhook signature on the raw request body. Check event id for idempotency so replays do nothing twice. Check invoice id, amount, and currency in euros against the stored invoice before marking paid. Handle failure, refund, dispute, and chargeback events so status can move back from paid when money is returned. Log provider event ids for reconciliation, without logging secrets or card data.

Proof needed: tests for a forged webhook, a replayed webhook, a wrong-amount webhook, a wrong-currency webhook, and a refund after payment. None may leave the invoice wrongly paid.

### 3. Validate money on the server

Do not trust a client-supplied total. Build the total from server-held line items or a server-validated amount, reject negative and malformed values, define rounding to euro cents, and store amounts in integer cents or a decimal type, not binary floating point. Decide and document VAT treatment for translators, including reverse-charge wording where relevant, with qualified tax advice for the countries you will sell into.

Proof needed: boundary tests for zero, negative, very large, fractional-cent, and missing amounts, plus worked examples a translator can check by hand.

### 4. Fix password reset and account security

Use a long random token, store only its hash, expire it quickly, delete it after one use, rate-limit requests and attempts, give the same response whether or not the email exists, enforce a sensible password rule, and invalidate other sessions after a reset. Add basic protections that the fixture does not show, such as secure session cookies, CSRF protection where cookies are used, and rate limits on sign-in.

Proof needed: tests for expired, reused, guessed, and malformed tokens, and a check that an old session no longer works after reset.

### 5. Rotate secrets and remove them from the repo

Treat any real key in `config/production.py` as compromised. Rotate the database and analytics keys, move secrets to the deployment secret store, use separate keys per environment, restrict each key to the minimum access, and scan the repo and history for other secrets. Document who can access production and how access is revoked.

Proof needed: old keys no longer work, the app runs with injected secrets, and a secret scan is clean.

### 6. Make the privacy page true, then make it complete

Either stop sending email addresses to analytics, which is the better default, or name the provider and purpose honestly. Send the minimum data needed; an internal user id is usually enough, and even that needs a lawful basis and retention limit. Publish a complete privacy notice covering controller identity, data collected, purposes, legal basis, subprocessors, retention, rights, transfers, cookies, and contact. Put data-processing terms in place with the analytics, email, hosting, and payment providers. Add terms of service, pricing, renewal, cancellation, and refund terms before taking money.

Proof needed: a data-flow list that matches the code, checked field by field, and privacy and terms pages that match that list.

### 7. Prove backup and restore, with alerts

Fix the nightly job, alert a human on failure, keep backups encrypted and separate from the production database, and run a timed restore into a clean environment. Define how much data loss is acceptable and how long recovery may take, then test against those numbers. Repeat the restore drill on a schedule.

Proof needed: a dated restore report showing a recent backup restored, invoice counts and totals checked, and the time taken. A green backup job alone is not proof.

### 8. Make deletion and export honest

Before deleting, offer an export of invoices and account data. Confirm identity, cancel billing, then delete or anonymise the user, invoices, tokens, and analytics identifiers according to a written retention schedule. Keep only what tax or payment law requires, for the stated period, and say so plainly. The response must not claim full deletion if records remain.

Proof needed: a test account deleted end to end, with checks in the database, analytics, email, and payment systems, and a record of what was kept and why.

### 9. Add the minimum operating kit for paying strangers

Error monitoring and alerting for the app, webhook, email, and backups. A support contact with stated hours. A status and incident process. Dependency and security updates. A way to refund a customer and to reconcile provider payouts with invoices. Records for your own VAT and accounting. A short runbook for database loss, provider outage, leaked secret, and a customer reporting someone else's invoice.

Proof needed: one rehearsed incident, one test refund, and one reconciliation from provider record to invoice status.

### 10. Write the missing product documentation from behaviour, not hope

Expand the README into setup, configuration without secret values, architecture, data model, routes, webhook contract, backup and restore steps, support process, and known limits. Add user-facing help for creating an invoice, getting paid, VAT choices, exporting data, and deleting an account. Keep the documentation beside the code and update it in the same change as behaviour.

Proof needed: a new developer can run the app locally from the docs alone, and a translator can complete a first invoice without asking you.

## What can wait

These matter for growth, not for the right to charge the first customers:

- Currencies beyond euros, and exchange-rate handling. The niche promise is euros; keep it narrow at launch.
- Team accounts, roles, and multi-user firms. Freelance translators are solo by definition in your positioning.
- Integrations with accounting packages, banks, and translation tools.
- Fancy invoice templates, branding controls, and a template gallery. One clean, legally complete template is enough.
- Advanced analytics dashboards. First remove unnecessary personal data; insight can come later.
- Automated chasing sequences beyond a simple due-date reminder, late-fee automation, and client portals.
- Native mobile apps. A responsive web app that works on a phone is enough to start.
- Public marketing pages beyond a clear offer, price, terms, privacy, and support contact.

One caution: invoice numbering, issue and due dates, client details, line items, and VAT wording may look like features, but in many European countries they are legal requirements for a valid invoice. Those belong in must-fix, confirmed for your launch countries, not in can-wait.

## A realistic path to next month

- Week 1: invoice ownership, webhook verification, server-side money validation, secret rotation.
- Week 2: password reset hardening, deletion and export, analytics data reduction, privacy and terms with legal and tax review.
- Week 3: backup fix and restore drill, monitoring and alerts, refund and reconciliation rehearsal, documentation.
- Week 4: invite a small group of translators to use it free on real but low-risk invoices, fix what they hit, rerun every proof test, then open paid sign-ups to a capped first cohort.

If any must-fix item is still open at the end of week 4, delay charging. A short delay costs less than refunding strangers after a privacy or payment failure.

## Questions for the owner

1. Which countries will the first paying translators be in, and have you taken VAT and e-invoicing advice for those countries?
2. What exactly will strangers pay for: a subscription to use the app, a fee per invoice, or payment of the translator's invoice through your app?
3. Which payment provider will you use, and who bears refund, dispute, and chargeback costs?
4. Are the keys in `config/production.py` real production values, and who else has had access to this repo?
5. How many paying users do you expect in the first month, and who answers support when you are unavailable?

## Bottom line

You have a recognisable invoicing skeleton for a clear niche. You do not yet have a product you can safely charge strangers for. Fix access control, payment trust, secrets, privacy truth, and proven restore first. Those five, plus honest deletion, basic operations, and documentation that matches behaviour, are the difference between a demo that works and a business that can be trusted with other people's money.
