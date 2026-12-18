# Ship check: invoicing app for freelance translators

## Verdict

**No-go for charging strangers today. Conditional go next month only if every P0 item below is fixed and proved with tests.**

The core idea is present in miniature: a user can create an invoice in euros, view an invoice, receive a password-reset email, have an invoice marked paid by a payment webhook, and delete the user record. That is a working skeleton, not yet a safe paid product. Several defects let strangers see other people's invoices, fake a payment, or use a leaked production secret. The privacy page also says the opposite of what the analytics code does, and backups have not succeeded for 30 days.

This review is based only on the files supplied: `README.md`, `app/analytics.py`, `app/auth.py`, `app/invoices.py`, `app/payments.py`, `config/production.py`, `ops/backups.md`, and `web/privacy.html`. No running deployment, test suite, database schema, dependency list, checkout flow, terms, or support process was supplied. Anything not shown is treated as unproven, not as safe.

## Where things stand

### What exists

- A one-line product statement: working invoicing for freelance translators, prices in euros.
- Invoice creation with an owner, a euro total, and status `open`.
- Invoice retrieval by invoice ID.
- Password reset by emailed token.
- A payment webhook that marks an invoice paid on `payment.succeeded`.
- Account deletion that deletes the user record.
- Analytics events sent to an outside provider with user ID and email address.
- A nightly backup job is configured.
- A one-sentence privacy page.

### What is not evidenced

- Sign-up, login, session handling, email verification, or password rules.
- A checkout, price, subscription, trial, entitlement check, invoice for your own fees, refund, cancellation, failed-payment, or chargeback flow.
- Client records, invoice line items, sequential invoice numbers, issue and due dates, tax or VAT handling, payment terms, PDF or email delivery to the translator's client, reminders, or exports.
- Tests, continuous integration, staging, deployment instructions, monitoring, alerting, logging, incident response, or a support channel.
- Terms of service, refund policy, data-processing terms, cookie information, or a complete privacy notice.

## Must fix before charging anyone

### P0: Stop strangers harming users or faking money

1. **Invoice access control is missing.** `get_invoice` in `app/invoices.py` loads and renders any invoice by ID without checking that the requester owns it. If IDs are guessable or shared in links, one translator can read another translator's invoices. Require authentication, check `invoice.owner == request.user.id` on every read and change, and return the same not-found response for missing and foreign invoices. Add a test where user B cannot read user A's invoice.

2. **The payment webhook trusts anyone.** `app/payments.py` accepts JSON and marks an invoice paid when `type` is `payment.succeeded`. There is no provider signature check, amount check, currency check, replay protection, or idempotency. Anyone who can reach the endpoint can forge payment. Verify the provider signature on the raw request body, check the paid amount and EUR currency against the invoice, store the provider event ID so repeats do nothing twice, reject unknown invoices, and only allow valid status changes. Add tests for a forged event, a wrong amount, a duplicate event, and a genuine event.

3. **The client sets the invoice total.** `create_invoice` trusts `total_eur` from the request. A user or attacker can submit zero, a negative value, the wrong type, or a total that does not match the work billed. Calculate totals on the server from stored line items, for example words or hours, rate, discount, and VAT treatment. Validate money as integer cents or a decimal type, never as an unchecked request value. Reject negative and malformed amounts.

4. **A production secret is committed in code.** `config/production.py` contains a production database key in plain text. Treat it as compromised: rotate or revoke it, remove it from the repository and its history where practical, load secrets from the deployment secret store, and keep production and test credentials separate. Do the same review for the analytics key. Never print secret values in logs, tickets, or documentation.

5. **Password reset is unsafe and incomplete.** `app/auth.py` stores a reset token and later accepts it without visible expiry, single-use invalidation, rate limiting, or a check that the token exists. Store only a hash of a long random token, expire it quickly, invalidate it after one use and after a password change, limit requests, give the same response whether or not the email exists, and sign out other sessions after reset. Add tests for expiry, reuse, and an unknown token.

6. **Backups are effectively absent.** `ops/backups.md` says the nightly job last succeeded 30 days ago, restore has never been tested, and failure alerts do not exist. For a paid invoicing product, losing a month of invoices is a business-ending trust failure. Fix the job, alert on the first failure, keep encrypted copies away from the production host, and prove a restore into a clean environment. Record how much data can be lost and how long recovery takes, then test against those numbers.

### P0: Make the legal and privacy position truthful

7. **The privacy page contradicts the code.** `web/privacy.html` says no data is shared with third parties. `app/analytics.py` sends each event with user ID and email address to an analytics provider. Email, payment, hosting, and analytics providers are also third parties. Either stop sending email addresses to analytics and minimise events, or disclose every processor honestly. In practice, do both: send only the minimum event data, and publish a complete notice naming the controller, purposes, legal bases, processors, retention periods, user rights, international transfers if any, and a contact address. Add terms, a refund and cancellation policy, and a data-processing position suitable for translators who store client details.

8. **Account deletion is incomplete.** `delete_account` deletes only the user row. Invoices, reset tokens, analytics records, payment records, and backups may remain, while legally required invoice and tax records may need retention for a defined period. Define what is deleted at once, what is retained and why, and what is anonymised. Require confirmation and recent authentication, offer an export before deletion, and make deletion cover sessions and reset tokens.

9. **An invoice must be usable and lawful for a translator.** The current record has only owner, total, and status. Before charging, an issued invoice needs at least the translator and client identity, a unique sequential number, issue date, due date, description of the translation work, net amount, VAT rate and amount or the reason VAT is not charged, gross amount in euros, and payment details. Issued invoices should not be silently editable or deletable; corrections should leave an audit trail. Confirm the exact fields for the countries you will sell in first, because VAT and retention rules differ.

### P0: Prove it can be operated

10. **Add a minimum safety net.** There are no supplied tests or run instructions. Before launch, add automated tests for ownership, webhook verification, totals, reset tokens, deletion, and backup restore; run them on every change; document install, configuration, deployment, rollback, and support steps in the README; add error monitoring, uptime checks, and alerts that reach a human. Test the full paid path with the payment provider in test mode, then with one small real payment and a refund.

11. **Decide and build the actual charging flow.** The supplied code marks a translator's invoice paid, but it does not show how you charge translators. You still need a price in euros, checkout, access control for paying and non-paying users, receipts for your fees, failed-payment handling, cancellation, refunds, and VAT treatment for your own sales. Do not open public sign-up until a stranger can pay, get access, cancel, and get help without manual database edits.

## What can wait

These are valuable, but they should not delay a safe first paid release once the P0 list is proved:

- Multi-currency support beyond euros, provided the product is clearly sold as euro-only at launch.
- Teams, multiple seats, roles, and accountant access.
- Bank feeds, accounting integrations, automatic payment matching, and recurring invoices.
- Advanced reports, dashboards, forecasting, and rich product analytics. Basic, privacy-respecting usage counts are enough at first.
- Automated late-payment chasing beyond one simple reminder, client portals, and online card payment for the translator's own clients if bank transfer is the launch method.
- Mobile apps, offline mode, elaborate templates, and translation-specific extras such as translation-memory imports.
- Public marketing pages beyond a clear offer, price, terms, privacy notice, and support contact.

## Suggested order for the next month

**Week 1: Close the holes.** Rotate the exposed secret, add invoice ownership checks, verify webhooks, calculate totals on the server, and harden password reset. Write the failing tests first for each defect.

**Week 2: Protect the data.** Fix and alert backups, prove a restore, minimise analytics, rewrite the privacy notice, add terms and refund rules, and complete export and deletion.

**Week 3: Make it sellable.** Add the legal invoice fields and numbering, your own checkout and entitlement flow, receipts, cancellation, and support contact. Run the whole journey as a new translator.

**Week 4: Prove and rehearse.** Freeze features, run the full test suite, restore from backup again, test forged webhooks and foreign-invoice access, do one real payment and refund, write the incident and rollback notes, then invite a small paid cohort before opening to everyone.

## Documentation of the app as it actually behaves

### Purpose and users

The app is an invoicing tool for freelance translators. Prices are in euros. The supplied README gives no setup, deployment, pricing, or support information.

### Current behaviour

- **Create invoice:** An authenticated request is assumed. The app reads `total_eur` from the request JSON, stores it with the current user's ID and status `open`, and returns the inserted record. It does not calculate the total or store client, line-item, tax, date, or invoice-number fields in the supplied code.
- **View invoice:** The app loads an invoice by ID and renders it. The supplied code does not check who is asking.
- **Password reset:** The app creates a token for an email address, stores it, and emails it. Presenting a token sets a new password for the stored email address. No expiry or single-use rule is shown.
- **Payment webhook:** A request whose JSON type is `payment.succeeded` marks the named invoice paid and returns `ok`. No signature, amount, or currency verification is shown.
- **Delete account:** The app deletes the current user record and returns `deleted`. No related-record handling is shown.
- **Analytics:** Each tracked event is sent to an outside analytics provider with the user's ID and email address.
- **Privacy page:** The page states that data is not shared with third parties. That statement is false while analytics, email, payment, and hosting providers receive data.
- **Backups:** A nightly job is configured, but the last successful run was 30 days ago, restore has never been tested, and backup failures raise no alert.
- **Configuration:** Production and analytics keys are stored in `config/production.py`. Their values must not be copied into documentation.

### Known limits to state to early users

Until the P0 work is done, the honest user-facing position is that the app is a private trial, not a paid service for strangers. Do not promise secure invoice storage, reliable payment status, complete deletion, or no third-party sharing, because the current code does not support those promises.

## Owner questions

1. Which countries will you sell in first, and where is the business established for VAT and privacy law?
2. Will translators pay a monthly subscription, a yearly subscription, or a fee per invoice, and at what euro price?
3. Which payment provider will you use for your own charges, and is the existing webhook meant for your fees or for payments from translators' clients?
4. How long must invoices and payment records be retained for tax and accounting in your launch countries?
5. What support hours, response time, cancellation terms, and refund policy are you willing to publish?

Recommended defaults if you want to move now: launch in one country first, charge one monthly euro subscription, keep analytics free of email addresses, retain financial records only for the period your accountant confirms, and publish a plain cancellation and refund policy before the first charge.
