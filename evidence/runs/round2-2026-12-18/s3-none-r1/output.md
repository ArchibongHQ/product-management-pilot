# Ship-check: invoicing app for freelance translators

## Verdict

**No-go for charging strangers next month in its current state.** The core idea is present in miniature: a user can create an open invoice in euros, fetch an invoice, delete their account record, reset a password, and have an invoice marked paid by a payment webhook. But the code shown has payment forgery, cross-user invoice access, exposed production secrets, a false privacy statement, untested and stale backups, and no operating documentation. Any one of the first four is enough to stop a paid launch to strangers. All are fixable, and none requires rebuilding the product.

This assessment is based only on the eight files in the fixture. There is no entry point, route table, database schema, login or signup code, checkout creation code, dependency list, test suite, or deployment configuration in what was provided. Where behaviour depends on code that is not shown, I say so rather than assume it works.

## The app as it actually behaves

### Purpose and scope

- `README.md` says only: "Working invoicing for freelance translators. Prices in euros." There are no setup, run, deploy, support, or architecture instructions.
- Money is handled as a single euro total per invoice (`total_eur`). There is no multi-currency support, tax or VAT calculation, line items, client record, due date, invoice numbering, PDF, or emailing of invoices in the code shown.

### Invoices (`app/invoices.py`)

- `create_invoice` takes `total_eur` straight from the request JSON and inserts an invoice owned by `request.user.id` with status `open`. It performs no validation: a negative, zero, missing, or non-numeric total is not rejected in this code, and the total is whatever the client claims rather than computed server-side from line items.
- `get_invoice` looks up an invoice by ID and renders it. It does not check that the invoice belongs to the requesting user, or even that a user is logged in. Anyone who can guess or learn an invoice ID can read another translator's invoice. This is a classic insecure direct object reference.
- `delete_account` deletes the user row and returns "deleted". It does not delete or anonymise the user's invoices, reset tokens, or analytics data. Either personal and financial data is left behind after a deletion request, or (if foreign keys cascade elsewhere, which is not shown) financial records needed for tax and dispute handling vanish without a retention policy. Neither outcome is documented or decided.

### Payments (`app/payments.py`)

- `webhook` accepts any JSON body. If `type` is `payment.succeeded`, it marks the named invoice paid. There is no signature verification, no check that the event came from the payment provider, no amount or currency check against the invoice total, and no idempotency or duplicate-event handling.
- In practice, anyone who can reach the webhook URL can mark any invoice paid with one forged request, without paying anything. Conversely, a genuine payment for the wrong amount would also mark the invoice fully paid.
- There is no code shown for creating a checkout or payment link, handling failed or refunded payments, chargebacks, receipts, or reconciliation.

### Authentication (`app/auth.py`)

- `request_reset` creates a reset token, stores it in a `reset_tokens` table keyed by email, and emails it. `use_reset` looks the token up and sets the new password for that email.
- No expiry is set or checked, so a reset token appears to work forever. The token is not deleted or invalidated after use, so it can be replayed. Tokens are stored as-is in the database, so a database leak hands out live password-reset tokens.
- There is no rate limiting on reset requests or attempts, no check that the token row exists before using it, and no invalidation of existing sessions after a password change. How passwords are hashed inside `set_password`, and how login and sessions work, is not shown and cannot be verified.

### Analytics and privacy (`app/analytics.py`, `web/privacy.html`)

- `track` sends each event to an external analytics provider together with the user's ID and email address.
- The privacy page states: "We do not share your data with any third parties." That is false as the app behaves: email addresses are shared with the analytics provider, and a payment provider and email sender are also necessarily involved. The page names no data controller, purposes, retention periods, processors, or user rights. For paying users in the euro area this is both a trust problem and a legal exposure, and sending raw email addresses to analytics is more personal data than product analytics needs.

### Configuration and operations (`config/production.py`, `ops/backups.md`)

- Production secrets (a database key and an analytics key) are hard-coded in a config file in the repo. Anyone with repo access has production credentials. Moving them out is not enough; they must be rotated, because they have already been exposed to every clone and to repo history.
- Backups are described as a nightly job, but the last successful run was 30 days ago, a restore has never been tested, and there are no failure alerts. In effect there is no proven way to recover paying users' invoices after data loss, and nobody would notice further backup failures.

## Must fix before charging anyone

These are launch blockers, in priority order. Each needs a test or a demonstrated check, not just a code change.

1. **Payment webhook integrity.** Verify the provider signature on every webhook, reject unsigned or mismatched events, check amount and currency against the invoice, and make processing idempotent so duplicate events are harmless. Prove a forged `payment.succeeded` request no longer marks anything paid.
2. **Invoice authorisation.** `get_invoice` must require a logged-in user and return only invoices that user owns (404 or 403 otherwise). Audit every other endpoint for the same pattern. Prove user A cannot read user B's invoice by ID.
3. **Secrets.** Rotate the database and analytics keys, remove them from the repo and its history, and load secrets from the hosting platform's secret store or environment. Confirm the old keys no longer work.
4. **Password reset safety.** Tokens must be single-use, expire quickly (an hour or less), be stored hashed, and be rate limited on both request and use. Changing a password should invalidate other sessions. Verify how passwords are hashed; if that cannot be shown, treat it as a blocker too.
5. **Invoice creation validation.** Validate `total_eur` server-side (present, numeric, positive, sensible bounds) and decide whether totals are computed from line items. Reject bad input with a clear error instead of storing it.
6. **Privacy truthfulness.** Either stop sending email addresses to analytics (send a pseudonymous ID, or drop analytics for launch) or disclose it properly. Rewrite the privacy page to match reality: controller, what is collected, why, processors (analytics, payments, email), retention, and how users exercise access and deletion rights. Do not charge people under a privacy statement that contradicts the code.
7. **Account deletion and retention.** Decide and implement what deletion removes, what is anonymised, and what financial records are retained for tax and disputes, for how long. Make `delete_account` carry out that policy across invoices, tokens, and analytics, and tell users the policy before they pay.
8. **Backups that are proven.** Get the nightly job succeeding again, alert on failure, and perform a timed restore into a clean environment. Repeat the restore test on a schedule. Charging for an invoicing tool whose records cannot be recovered is not defensible.
9. **The commercial basics for strangers.** Before taking money you need, at minimum: clear pricing in euros including whether VAT is included, terms of service, refund and cancellation policy, how receipts or your own invoices to subscribers are issued, a support contact with a stated response expectation, and a payment provider account in good standing with failed-payment and chargeback handling. If subscribers are consumers in the EU, check VAT treatment for digital services in their countries rather than assuming one rate.
10. **Minimum operating docs.** A short runbook: how to deploy, where secrets live, how to restore a backup, how to rotate keys, how to handle a payment dispute, and who is on call. The current two-line README means only the original author can operate this safely.

## What can wait

- Multi-currency support, if launch is explicitly euro-only for freelance translators and the pricing page says so.
- Line items, VAT calculation on translators' invoices, PDFs, recurring invoices, reminders, and integrations. Useful, but only after the blockers; be honest in marketing about what is not there yet.
- Richer analytics, dashboards, and reporting. In fact, less analytics is better until the privacy position is sorted.
- Performance and scaling work, design polish, localisation beyond your launch market, and automated dunning beyond the payment provider's defaults.
- A full documentation site. The runbook and accurate user-facing pages come first; exhaustive docs can grow with the user base.

## Suggested order for the next month

Week 1: webhook verification, invoice authorisation, secret rotation, reset-token fixes, input validation, each with tests. Week 2: privacy rewrite and analytics data reduction, deletion and retention implementation, backups fixed and restore proven. Week 3: pricing, terms, refunds, receipts, support route, VAT check, runbook. Week 4: invite a small number of friendly translators to pay real money, watch payments, backups, and support load, then open to strangers only if that pilot is clean. If the blockers slip, slip the launch date rather than charging first and fixing later: the failure modes here are forged payments and leaked invoices, which are much harder to forgive after money has changed hands.

## Questions for the owner

1. Who exactly will be charged: translators paying a subscription, or their clients paying invoices through the app, or both?
2. Is this fixture the whole codebase, or an excerpt? Where are login, signup, checkout creation, and deployment defined?
3. Which payment provider is used, and is the account approved for live payments?
4. In which countries will the first paying users be, and are they consumers or businesses for VAT purposes?
5. Where is the app hosted, and who besides you can access production and the repo?
6. Are there existing users or real invoices in the database already, and have the exposed keys ever protected real data?
7. What refund and cancellation promise do you want to make, and who answers support?
8. How long must invoice records be kept for tax reasons in your jurisdiction, and does that override full deletion on request?
