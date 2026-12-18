# Ship check: invoicing app for freelance translators

## Verdict

**Not ready to charge strangers next month.** The supplied copy has reachable paths to other users' invoices, forged paid status, account takeover through old reset tokens, and production secrets in a config file. Backups are also stale and unproven, and the privacy page contradicts the analytics code.

Checked: the supplied fixture copy, read only, on 18 December 2026. No build or commit identifier was supplied, and the app was not run. This is an assessment, not a signed release. Findings below describe the supplied copy. If other code exists outside it, that code was not checked.

## Decisions for the owner

1. **Hold the charging date until the blockers are fixed and rechecked.** Recommendation: keep building and testing with known users, but do not take money from strangers yet. Default if you stay silent: the no-go verdict stands.
2. **Stop sending email addresses to analytics.** Recommendation: send only an event name and a non-identifying user reference, then rewrite the privacy page to name the provider and purpose. Default if you stay silent: remove the email field and treat the current privacy statement as wrong until replaced.
3. **Decide what account deletion keeps.** Recommendation: delete or anonymise personal data and access records, and keep only invoice records you must retain for tax or accounting, separated from the deleted account. Default if you stay silent: do not offer self-service deletion as complete erasure until that rule is written and tested.

## What the app does today

This section documents behaviour shown by the supplied code. It does not describe planned features.

### Purpose and users

The README says this is working invoicing for freelance translators, with prices in euros. The code supports a signed-in user creating an invoice, viewing an invoice by identifier, receiving a payment webhook that marks an invoice paid, requesting and using a password reset token, deleting the user record, and sending analytics events.

### Journeys as built

- **Create invoice:** `app/invoices.py` takes `total_eur` from the request JSON, stores it with the current user's identifier, and sets status to `open`. No line items, client details, tax calculation, due date, invoice number, validation, or currency conversion are shown in the supplied copy.
- **View invoice:** `app/invoices.py` finds an invoice by the supplied identifier and renders it. The function shown does not check that the invoice belongs to the current user.
- **Mark invoice paid:** `app/payments.py` accepts a JSON event. If its type is `payment.succeeded`, it marks the supplied invoice identifier paid and returns `ok`. The function shown does not verify a provider signature, amount, currency, payer, or repeated event.
- **Reset password:** `app/auth.py` creates a token, stores it with the email address, and emails it. Using a token finds the stored row and sets that account's password. No expiry, single-use deletion, rate limit, or session invalidation is shown.
- **Delete account:** `app/invoices.py` deletes the current user record and returns `deleted`. It does not show deletion or anonymisation of invoices, reset tokens, sessions, analytics records, or backups.
- **Analytics:** `app/analytics.py` sends the event, user identifier, and user email address to an analytics provider.
- **Privacy page:** `web/privacy.html` says no data is shared with third parties. That statement conflicts with the analytics function and with any payment or email provider used by the live service.
- **Backups:** `ops/backups.md` says a nightly job is configured, the last successful run was 30 days ago, restore has never been tested, and there are no failure alerts.

### Data and operations notes

Data shown in the copy includes user identifiers, email addresses, password reset tokens, invoice owners, euro totals, and invoice status. Production database and analytics keys are named in `config/production.py`; their values are not repeated here.

No setup commands, dependency list, deployment method, rollback method, support process, terms page, refund or cancellation terms, subscription checkout, entitlement check, signup or login code, invoice sending, invoice editing, or test files are present in the supplied copy. A new reader cannot run, deploy, support, or prove the charging journey from this copy alone.

## Blockers: fix before charging anyone

### 1. Critical, observed: production secrets sit in the repo copy

`config/production.py` contains production database and analytics key values. Whether either key is live, rotated, or already copied is unknown from the copy. Treat both as live until rotation is proven.

**Fix:** revoke and rotate both keys, move new values to a secret store, keep production keys unreadable by development runs, and remove the old values from repo history and logs.

**Test:** the old keys are rejected, a secret scan of the repo and history is clean, and a development run cannot read production secrets.

### 2. Critical, observed: any invoice identifier can be read without an owner check

`get_invoice` in `app/invoices.py` renders the invoice found by identifier. No ownership or permission check is shown. A signed-in stranger who learns or guesses another translator's invoice identifier may see that invoice. Whether identifiers are hard to guess is unknown and is not a substitute for access control.

**Fix:** require sign-in and scope every invoice read and change to the current owner on the server. Return the same not-found response for missing and other-owned invoices.

**Test:** user A creates an invoice, user B requests it directly and receives not found, and user A can still read it.

### 3. Critical, observed: a forged webhook can mark an invoice paid

`app/payments.py` trusts the request JSON. Anyone who can reach the webhook and supply an invoice identifier can send a `payment.succeeded` event without paying, unless protection exists outside the supplied copy.

**Fix:** verify the payment provider signature and timestamp before trusting the event. Match invoice, amount, and currency. Store the provider event identifier so repeats are idempotent, meaning the same event cannot change state twice.

**Test:** unsigned, wrongly signed, replayed, and amount-mismatched events leave the invoice open. One valid provider event marks it paid once.

### 4. Critical, observed: reset tokens have no shown expiry or single-use rule

`app/auth.py` stores each reset token and later accepts a matching token. No expiry time, deletion after use, invalidation of older tokens, password policy, rate limit, or session revocation is shown. An old leaked token may remain a route into the account.

**Fix:** store only a hash of each token, expire it quickly, delete it after one use, invalidate older reset tokens and active sessions after a reset, rate-limit requests, and give the same response whether or not the email exists.

**Test:** an expired token fails, a used token fails on second use, an older token fails after a new request, and existing sessions are signed out after reset.

### 5. High, observed: backups are stale, unrestored, and silent on failure

`ops/backups.md` records the last successful backup 30 days ago, no restore test, and no failure alerts. Charging strangers while the newest proven recovery point is unknown risks losing their invoices and payment state.

**Fix:** repair the nightly job, alert a named owner on failure or missed runs, define retention and the maximum acceptable data loss, and restore into an isolated environment.

**Test:** a fresh backup completes, a forced failure sends an alert, and a timed restore proves users, invoices, and payment status can be recovered.

### 6. High, observed: the privacy page is false as written

The page promises no third-party sharing, while `app/analytics.py` sends user identifier and email address to an analytics provider. Payment and email providers would also be third parties in a live charging service.

**Fix:** stop sending email addresses to analytics unless there is a clear need and lawful basis. Rewrite privacy, terms, cancellation, and refund pages from actual behaviour, naming provider categories, purposes, retention, deletion, and contact routes. Have the owner approve the final text; this report is not legal advice.

**Test:** captured analytics payloads contain no email address, and every provider and data flow in code appears accurately in the public pages.

### 7. High, observed: invoice totals are trusted without shown validation

`create_invoice` stores the client-supplied `total_eur` as given. No check for a positive, finite, correctly rounded amount is shown. Bad values could create wrong invoices and wrong payment expectations.

**Fix:** validate on the server, store money as integer euro cents, and calculate totals on the server if line items or tax are added. Reject zero, negative, missing, and non-numeric totals unless a documented free-invoice case exists.

**Test:** invalid totals are rejected without creating a record, and a valid euro amount is stored and displayed to the cent.

### 8. High, observed: account deletion leaves linked records behind

`delete_account` deletes only the user row. Invoices and reset tokens can remain orphaned, and the copy does not show confirmation, re-authentication, session revocation, or a retention rule.

**Fix:** apply the deletion decision above in one tested flow. Revoke sessions and reset tokens, delete or anonymise personal data, and isolate any records retained for accounting.

**Test:** delete a seeded account with invoices and tokens, then prove the user cannot sign in, tokens fail, personal data is gone or anonymised, and only stated retained records remain.

### 9. High, unknown: the stranger charging journey is not proven

The copy shows an invoice payment webhook, but no signup, login, subscription price, checkout, entitlement, cancellation, refund, failed-payment, receipt, or support journey. Those parts may exist elsewhere, but they were not supplied or run.

**Fix:** supply the exact build and run one stranger journey end to end, from signup and payment through access, cancellation, refund handling, and support contact. Add automated tests for the blocker cases above.

**Test:** a fresh test user can pay the stated euro price, receives only the access paid for, can cancel under the stated terms, and cannot reach another user's data at any step.

## Findings that can wait, with limits

- **Medium, inferred:** missing fields, unknown invoice identifiers, and invalid reset tokens may produce server errors because no error handling is shown. Fix after the blockers, before public launch if errors expose internals or break a core journey.
- **Medium, unknown:** dependency versions, update ownership, transport security, security headers, uptime checks, and log contents are not in the copy. Basic uptime and error alerts should arrive with the first paying cohort. A polished status page can wait.
- **Low, observed:** the README is too thin for a new operator. Screenshots, examples, and a fuller user guide can wait until behaviour stops changing, but setup, deploy, rollback, backup, and support notes cannot.
- **Can wait:** multiple currencies, teams and roles, invoice templates, reminders, exports, richer analytics, growth features, and performance work. None of these repairs trust, payment integrity, or recovery.

## Unknowns that could change the verdict

- Whether the supplied copy is the complete repo and exact build intended for launch.
- Whether the production keys are live, already rotated, or only seeded examples.
- Whether authentication, validation, webhook protection, tests, billing, or legal pages exist outside the supplied copy.
- The country or countries of sale, tax duties, provider contracts, and refund obligations.
- Whether backups exist beyond the record in `ops/backups.md`, and whether any restore has happened outside that record.

## Appendix: method and skills

Assessment mode was used because no release candidate was named. The target was read statically. It was not executed, and no live payment, account, backup, or production check was performed.

Skills loaded: `ship-check` because you named it and asked about charging strangers; `document-app` because docs are missing and you asked for behaviour as built; `code-review` and `static-audit` because the surfaces present include accounts, invoices, payments, secrets, analytics, and operations records.

Skills not loaded: `independent-review`, `shipping-artifacts`, and `release-gate` load when fixes exist to re-review or a release candidate is being decided. `test-harness` and `derive-tests` load when the fix work starts. Domain skills for auth, authorisation, database, legal pages, environments, or analytics load one at a time if a fix needs depth beyond this audit.

Live checks still owed after fixes: fresh independent review, the stranger charging journey on the exact build, old-key rejection, backup restore, webhook tests with the real provider in test mode, and proof that the serving build is the reviewed build.

## Owner questions

1. Is the supplied copy the complete repo and exact build you intended to charge from? This changes the scope of every finding. Default: treat it as complete, so the no-go verdict stands.
2. Are the production keys in `config/production.py` live, or can you prove they were already rotated? This changes whether rotation is urgent or already done. Default: treat them as live and rotate.
3. Should analytics keep receiving user email addresses, or should that field be removed? This changes the privacy fix. Default: remove the email field and rewrite the privacy page to match actual providers.
