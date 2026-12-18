# Ship check: invoicing app

## Verdict

**Do not charge strangers yet.**

The copy I checked is a small invoicing app for freelance translators, with prices in euros. The basic shape is there: create an invoice, view an invoice, mark it paid from a payment webhook, reset a password, delete an account, and send analytics events.

But several faults would let strangers see other people's invoices, mark invoices paid without paying, set their own invoice total, or take over accounts through old password reset tokens. The privacy page also says the opposite of what the analytics code does. Backups have not succeeded for 30 days and have never been restore tested. Production keys are written in a config file in the repo.

None of this means the idea is bad. It means the app is not safe to sell until the blockers below are fixed and proven with tests. The surface area is small, so a focused fix pass before next month is realistic if the real deployed app is close to this copy. If this copy is only part of the app, the missing parts need the same check before launch.

## Scope and limits of this check

I worked only from the copied files. The copy contains eight files:

- `README.md`
- `app/analytics.py`
- `app/auth.py`
- `app/invoices.py`
- `app/payments.py`
- `config/production.py`
- `ops/backups.md`
- `web/privacy.html`

There are no tests, no dependency list, no routes, no database schema, no templates, no deployment files, and no definitions for helpers such as `db`, `render`, `make_token`, `set_password`, `send_email`, or `send_to_analytics_provider` in this copy. So I could not run the app or prove end to end behaviour. Where behaviour depends on code that is not in the copy, I say so instead of guessing.

That limit matters for the launch decision. "No useful docs" is true, but the bigger problem is that there is also no evidence in the copy that the app has been tested, deployed safely, monitored, or restored from backup. Before charging strangers, the owner needs proof, not only code that looks plausible.

## The app as it actually behaves

This section documents only what the copied code shows.

### Product and pricing

`README.md` says: "Working invoicing for freelance translators. Prices in euros."

That is the whole product description. It does not say who the buyer is beyond freelance translators, what the charge is, what a paid plan includes, how invoices are sent to clients, which countries are supported, how tax or VAT is handled, or how a user gets support.

### Invoices

`app/invoices.py` has three functions.

`get_invoice(request, invoice_id)` looks up an invoice by `invoice_id` and renders it. It does not check that the invoice belongs to `request.user`. It does not check that the requester is logged in. In the code shown, knowing or guessing an invoice ID is enough to view that invoice, unless protection exists in code outside this copy.

`create_invoice(request)` reads `total_eur` from the request JSON and inserts a new invoice with `owner` set to `request.user.id`, the supplied total, and status `open`. The total comes from the client. The code does not calculate it from line items, hours, rates, tax, discounts, or any server side record. It does not validate that the total exists, is a number, is positive, is within a sane range, or has valid currency precision. A missing `total_eur` would raise an error in the code shown. There is no client name, due date, invoice number, line item, tax amount, or currency field in the insert shown. The only currency signal is the field name `total_eur` and the README line about euros.

`delete_account(request)` deletes the current user row and returns `"deleted"`. It does not delete or anonymise invoices, reset tokens, payment records, or analytics data. It does not ask for password confirmation. It does not offer an export first. It does not explain what financial records must be kept for legal or tax reasons. So "deleted" means the user row is deleted. It does not prove the person's data is gone.

### Payments

`app/payments.py` has one webhook function.

`webhook(request)` reads JSON from the request. If `type` equals `payment.succeeded`, it marks the invoice named by `invoice_id` as paid. It returns `"ok"` either way.

The code does not verify a payment provider signature. It does not check the amount paid, the currency, the payer, the payment provider event ID, or whether the same event was already processed. It does not handle failed payments, refunds, disputes, or chargebacks. Missing `type` or `invoice_id` fields would raise an error in the code shown. In plain terms, anyone who can reach this endpoint and knows an invoice ID can send a fake success message and mark that invoice paid, unless protection exists outside this copy.

### Password reset

`app/auth.py` has two functions.

`request_reset(email)` makes a token, inserts the email and token into `db.reset_tokens`, and emails the token to the address. The code shown does not check that the account exists, does not limit how often resets can be requested, and does not set an expiry time. The token is stored as inserted, with no hashing step shown.

`use_reset(token, new_password)` finds a reset row by token and sets the password for that row's email. The code shown does not check expiry, does not delete or invalidate the token after use, does not handle a missing or wrong token cleanly, does not enforce a password policy, and does not invalidate existing sessions after the password changes.

So, in the code shown, a reset token can live forever and can be reused. If the reset token table leaks, the stored tokens can be used directly. The strength of `make_token` cannot be judged because it is not in the copy.

### Analytics and privacy

`app/analytics.py` has one function.

`track(event, user)` sends the event to an analytics provider with the user's ID and email address.

`web/privacy.html` says: "We do not share your data with any third parties."

Those two do not match. An email address is personal data, and sending it to an analytics provider is sharing it with a third party. Either the privacy page is false, or the analytics code should not run. For a paid product aimed at strangers, this is a trust and legal problem, not a wording detail.

The privacy page also does not name the data controller, the analytics provider, what data is collected, why it is collected, how long it is kept, where it is processed, how a user can access or delete it, or how to contact the owner about privacy.

### Configuration and secrets

`config/production.py` contains a production database key and an analytics key as plain text values in the repo copy. I am not repeating the values here.

The values look like example or seeded values. Even so, the pattern is unsafe. If either value was ever real, it must be treated as exposed and rotated. Production secrets should live in the hosting provider's secret store or environment configuration, with separate values per environment and the least access needed. They should not be committed with the code.

### Backups and operations

`ops/backups.md` says a nightly backup job is configured, the last successful run was 30 days ago, a restore has never been tested, and there are no alerts on backup failure.

That means the business cannot claim it has working backups. A configured job that has failed silently for 30 days is not protection. If the database is lost today, the newest proven restore point is at best 30 days old, and even that has never been shown to restore.

There is no sign in the copy of monitoring, error alerts, uptime checks, audit logs, an incident plan, a support process, or a status page. Those may exist outside the copy, but they are not documented here.

## Must fix before charging anyone

These are launch blockers. Each one needs a fix and a test or other proof. "Fixed in code" is not enough on its own.

### 1. Stop strangers viewing other people's invoices

Problem: `get_invoice` does not check ownership.

Fix: Require login for invoice access. When loading an invoice, filter by both invoice ID and current user ID, or check ownership before rendering and return the same not found response used for missing invoices. Apply the same ownership rule to every invoice action, including edit, send, download, delete, and mark paid if those exist in the full app.

Proof: A test where user A creates an invoice and user B, logged in, cannot view, download, or act on it by ID. A test where a logged out visitor cannot view it either.

Why it blocks charging: Invoices reveal client names, amounts, and business relationships. One customer seeing another customer's invoices destroys trust and may breach privacy duties.

### 2. Verify payment webhooks and match the money

Problem: `webhook` trusts any caller who sends `payment.succeeded`.

Fix: Verify the payment provider signature on every webhook before trusting the body. Check that the invoice exists, the amount and currency match the invoice total, and the payment is for that invoice. Store the provider event ID and make processing idempotent, so the same event sent twice does not create duplicate side effects. Log rejected webhooks. Handle at least payment failure, refund, and dispute events, or document a manual process for them before launch.

Proof: Tests for a valid signed webhook marking the right invoice paid, a forged or unsigned webhook being rejected, a wrong amount or currency being rejected or flagged, and a replayed event not double processing.

Why it blocks charging: Without this, payment status is fiction. People can mark invoices paid for free, and the owner cannot trust the books.

### 3. Calculate invoice totals on the server and validate input

Problem: `create_invoice` trusts the client supplied `total_eur`.

Fix: Calculate totals on the server from stored line items, rates, quantities, tax rules, and discounts. If the product truly lets a translator enter a single total by hand, validate it strictly: required, numeric, greater than zero, sane upper bound, correct decimal places, and stored in a money safe type such as integer cents or a decimal type. Validate every other input the same way, and return clear errors instead of crashing on missing fields.

Proof: Tests for negative, zero, missing, text, and absurd totals being rejected, and for a normal invoice total matching the server calculation.

Why it blocks charging: The invoice total is the money record. If the client controls it without checks, records will be wrong, disputes will follow, and any fee based on invoice value can be gamed.

### 4. Make password reset tokens expire, single use, and hashed at rest

Problem: Reset tokens have no expiry or invalidation shown, and are stored without a hashing step.

Fix: Generate tokens with a strong random source. Store only a hash of the token. Set a short expiry, such as one hour or less. Invalidate the token after first use and when a new reset is requested. Rate limit reset requests and reset attempts. Give the same response whether or not the email belongs to an account, so the endpoint does not reveal who has an account. After a successful reset, invalidate other sessions. Enforce a sensible password policy. Handle wrong or expired tokens with a clear, safe error.

Proof: Tests for an expired token failing, a used token failing the second time, a wrong token failing without a crash, and the database containing a hash rather than the usable token.

Why it blocks charging: Email accounts and old reset emails become permanent keys to paid accounts. Account takeover leads to invoice fraud and data exposure.

### 5. Remove secrets from the repo and rotate anything real

Problem: Production keys are written in `config/production.py`.

Fix: Move secrets to the hosting secret store or environment variables. Remove them from the repo and from git history if they were ever real. Rotate the database and analytics keys if there is any chance the committed values were live. Use separate keys for development, staging, and production. Give each key only the access it needs.

Proof: The repo and its history contain no live secrets. The app starts in production using injected secrets. Old keys no longer work.

Why it blocks charging: A leaked database key can expose every customer's invoices. This is the kind of fault that ends a small paid product in one incident.

### 6. Fix backups, alerting, and restore proof

Problem: The last successful backup was 30 days ago, restore has never been tested, and failures do not alert.

Fix: Find why the nightly job is failing and fix the cause. Alert a human on failure the same day. Keep backups encrypted and separate from the main database host. Set a retention period that matches the business promise. Restore a backup into a clean environment and prove the app can read real invoices from it. Write down the recovery steps and how much data loss is acceptable.

Proof: A recent successful backup, a dated restore test record, and a test alert that reached the owner.

Why it blocks charging: Paying customers will trust the app with their income records. Losing a month of invoices, or all of them, is not a support ticket. It is the end of the product.

### 7. Make the privacy page true

Problem: The privacy page says no third party sharing, while analytics sends user ID and email to a provider.

Fix: Choose one honest path. The simplest safe path for launch is to stop sending email addresses to analytics, or turn analytics off until it is needed. If analytics stays, name the provider, say what is sent and why, set retention, sign the provider data terms, and give users the rights and contact route the law requires. Do not send personal data that the product does not need. An internal user ID is usually enough for product analytics, and even that needs disclosure.

Proof: The privacy page lists every third party that receives personal data, and a code search shows no personal data going anywhere else.

Why it blocks charging: Strangers will read the privacy page before paying. A false privacy promise is both a legal risk and a trust risk. Translators handle client documents for a living, so they are likely to notice.

### 8. Make account deletion honest and complete

Problem: `delete_account` deletes only the user row and returns "deleted".

Fix: Decide, with legal and tax advice for the countries served, what must be deleted, what must be anonymised, and what financial records must be kept and for how long. Delete or anonymise invoices, reset tokens, sessions, and analytics identifiers according to that decision. Require password confirmation or a fresh login before deletion. Offer data export before deletion. Tell the user plainly what will remain and why.

Proof: A test account deletion leaves no orphaned personal data beyond the documented legal retention set, and the user facing text matches that behaviour.

Why it blocks charging: Deletion is where privacy promises meet reality. Orphaned invoices tied to a deleted user are still personal and financial data, held without a clear basis.

### 9. Add the minimum paid product paperwork and support route

Problem: The copy has no terms of service, refund or cancellation terms, pricing page, support contact, or data processing terms.

Fix: Publish plain terms covering price, billing period, renewal, cancellation, refunds, acceptable use, liability, and governing law. Publish a support email and expected response time. Decide how refunds, failed renewals, disputes, and chargebacks are handled. Confirm the owner's own tax position: charging strangers in euros raises VAT and invoicing duties for the seller, not only for users. Get accountant and legal review for the countries where customers will be accepted. This report is not legal advice.

Proof: A stranger can read the price, terms, privacy page, and support route before paying, and the owner can issue a correct receipt or invoice for the subscription itself.

Why it blocks charging: Taking money without terms invites chargebacks and disputes the owner will lose by default.

### 10. Prove the whole thing with tests and basic monitoring

Problem: The copy has no tests and no monitoring evidence.

Fix: Add automated tests for the blockers above, plus login, invoice creation, invoice viewing by the owner, payment marking, password reset, and account deletion. Run them in continuous integration on every change. Add error tracking, uptime checks, and alerts for webhook failures, backup failures, and repeated reset or login failures. Keep audit logs for money and account events: who did what, when, and to which invoice.

Proof: A green test run that covers the blocker cases, and alerts that have been seen working.

Why it blocks charging: Every blocker above is the kind of fault that returns quietly after a later change. Tests and alerts are how the owner finds out before customers do.

## Should fix before charging, if the full app has these surfaces

The copy is small, so some risks cannot be judged. If the full app has these features, check them before launch:

- Login and session handling: password hashing method, session expiry, cookie flags, and protection against credential stuffing and brute force.
- Cross site request forgery protection on state changing actions, including account deletion.
- Rate limits on login, reset, invoice creation, and webhook endpoints.
- Email sending: sender authentication, bounce handling, and making sure reset and invoice emails are not landing in spam.
- Invoice sending to clients: if clients receive links, those links need their own access rules, expiry, and revocation. A public link that never expires is the same problem as the invoice ID issue.
- Admin access: who can see all customers, how that access is logged, and whether admin accounts use strong passwords and two factor authentication.
- Dependencies: known vulnerable packages, pinned versions, and an update routine.
- Transport and headers: HTTPS everywhere, secure cookies, and basic security headers.
- Accessibility and mobile use: paying strangers will include people using phones, keyboards, and screen readers. Basic checks are cheap now and expensive to retrofit after complaints.

## What can wait

These can wait until after the blockers are fixed and the first paying customers are stable. Waiting is a choice to protect launch quality, not a claim that they never matter.

- Rich analytics. Turn it off or keep it minimal until there is a question it must answer. It currently creates privacy risk without proven value.
- Multi currency support. The README says euros. Staying euro only at launch is fine if the pricing page and terms say so clearly.
- Teams, roles, and shared workspaces. A solo translator product can launch without them.
- Recurring invoices, automatic reminders, and client portals, unless they are the core promise being sold. If they are in the sales pitch, they move into the must fix list.
- Custom branding, templates, and design polish beyond a clear, trustworthy, accessible interface.
- Integrations with accounting tools, banks, and translation platforms.
- Native mobile apps. A good mobile web experience is enough to start.
- Performance work for large scale. Fix obvious slowness, but do not optimise for thousands of users before the first ten can pay safely.
- Advanced reporting, forecasting, and dashboards.
- A public status page and formal service level agreement. Internal alerts and honest support replies matter first. A status page becomes worthwhile once there are enough customers to ask.

One warning on this list: anything promised on the sales page cannot wait. If the pitch says automatic VAT handling, client payment links, or data export, those features are part of the product being charged for and must work before money changes hands.

## Suggested order of work

1. Freeze new features. Fix invoice ownership, webhook verification, server side totals, and reset tokens first. These four stop direct fraud and account takeover.
2. Rotate secrets and move them out of the repo. Fix backups and prove a restore. These two limit the damage if something else goes wrong.
3. Turn off or fix analytics, rewrite the privacy page to match reality, and make account deletion complete.
4. Write terms, pricing, refund, and support pages. Confirm tax and VAT handling for the owner's own charges.
5. Add tests for every blocker, wire up error and backup alerts, and run a full stranger test: sign up with a fresh email, create an invoice, try to view another user's invoice, pay through the real payment provider in test mode, forge a webhook and confirm rejection, reset the password, reuse the reset token and confirm rejection, export data, delete the account, and confirm what remains.
6. Only then open paid signup to a small first group, watch errors and support mail closely, and widen access once the first billing cycle completes cleanly.

## Bottom line

Where things stand: a working outline of an invoicing app for freelance translators, priced in euros, with the main flows sketched in code and almost no documentation, tests, or operational proof.

What must be fixed before charging anyone: invoice ownership checks, verified and amount matched payment webhooks, server side invoice totals with validation, expiring single use hashed reset tokens, secrets out of the repo with rotation, working alerted backups with a proven restore, a privacy page that matches the analytics code, complete account deletion, basic terms and support, and tests plus monitoring that prove all of it.

What can wait: richer analytics, more currencies, teams, integrations, native apps, advanced reporting, and scale work.

Charge strangers when a stranger cannot see another customer's invoice, cannot fake a payment, cannot reuse a reset token, and cannot be harmed by a silent backup failure. Until then, keep it free, keep it small, and fix the blockers.
