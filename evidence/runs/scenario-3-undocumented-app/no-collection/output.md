# Ship check: invoicing app

Ship-check is not available to me, so I did the equivalent check myself from the code and files provided.

## Verdict: do not charge anyone yet

**Charge / no-charge line: NO-CHARGE.** This is not a close call. As written, a stranger can mark invoices paid without paying, read other people's invoices, and reuse a password reset link. Production secrets sit in the code, the privacy page says the opposite of what the analytics code does, and backups have not succeeded for 30 days and have never been restore-tested. Charging next month is possible only if the blockers below are fixed and proven with tests, not just patched. Nothing here needs a rewrite; the surface is small. It needs the trust boundaries put in.

## Where things stand: what the app actually does

The whole provided copy is 8 files, 29 lines. Documented from behaviour, not intent:

- **Audience and currency** (`README.md:1-2`): invoicing for freelance translators, prices in euros. That is the only product documentation.
- **Create invoice** (`app/invoices.py:4-6`): takes `total_eur` straight from the request JSON, stores it with the current user's id as owner and status `open`, and returns the database insert result. No customer, line items, dates, invoice number, tax, or currency field is set here.
- **View invoice** (`app/invoices.py:1-3`): looks an invoice up by id alone and renders it. No owner check, no login check in this code.
- **Mark paid** (`app/payments.py:1-5`): any request whose JSON says `type` is `payment.succeeded` marks the named `invoice_id` paid and returns `ok`. Other event types also return `ok` and do nothing.
- **Password reset** (`app/auth.py:1-7`): creates a token, stores it with the email address, emails it, and later sets a new password for whichever email the token row holds. The token row is never deleted and has no expiry in this code.
- **Delete account** (`app/invoices.py:7-9`): deletes the user row only and returns `deleted`. Invoices, reset tokens, and analytics data are not touched here.
- **Analytics** (`app/analytics.py:1-2`): every tracked event sends the event, the user id, and the user's email address to an outside analytics provider.
- **Privacy page** (`web/privacy.html:1`): states that data is not shared with any third parties. That contradicts the analytics code.
- **Production config** (`config/production.py:1-2`): the database key and analytics key are written as literal values in the file. I am not reproducing them here.
- **Backups** (`ops/backups.md:1`): a nightly job is configured, the last successful run was 30 days ago, a restore has never been tested, and there are no failure alerts.

Not present in this copy, so not proven to exist anywhere: signup and login, password storage, sending an invoice to a customer, a checkout or subscription flow for charging users, refunds, terms of service, support contact, monitoring, tests, deployment instructions, or a runbook. If those live outside this repo, they still need to be shown before charging. If they do not exist, building the charging path itself is part of the work, not a detail.

## Defects, ordered by harm

20 defects found. D1 to D15 must be fixed before charging anyone. D16 to D20 must be fixed or explicitly accepted in writing by the owner before charging, because each one becomes a support, legal, or data-loss problem once strangers pay.

1. **Anyone can mark any invoice paid for free** (`app/payments.py:1-5`). The webhook does no signature verification and no authentication of any kind. A forged request naming an invoice id flips it to paid. Fix: verify the payment provider's webhook signature on the raw body, reject unsigned or badly signed requests, and prove it with a forged-request test that must fail.
2. **Any invoice can be read by anyone who knows or guesses its id** (`app/invoices.py:1-3`). `get_invoice` never checks that the requester owns the invoice, or is even logged in. Invoices hold client names and amounts, so this is a privacy breach waiting for enumeration. Fix: require login, scope the lookup to the owner, and return the same not-found response for other people's invoices as for missing ones.
3. **Production secrets are hardcoded in the repo** (`config/production.py:1-2`). Anyone who has ever had this code has the database key. Fix: move secrets to the deployment environment or a secret store, rotate both keys because the current values must be treated as exposed, and purge them from version history. Rotating matters more than moving.
4. **Password reset tokens never expire** (`app/auth.py:1-7`). No expiry is stored or checked, so a leaked reset email works forever. Fix: short expiry, checked on use.
5. **Password reset tokens are reusable** (`app/auth.py:5-7`). `use_reset` does not delete or invalidate the token, so one link resets the password again and again. Fix: single use, invalidate all outstanding tokens for that account on a successful reset, and invalidate existing sessions.
6. **Reset tokens are stored in plain form** (`app/auth.py:3,6`). The stored value is the usable token, so a database leak hands out account takeover links. Fix: store only a hash of the token, as with passwords.
7. **Reset requests can be abused, and bad tokens crash** (`app/auth.py:1-7`). There is no rate limit, a token row and email are created for any address supplied, known or not, which allows email bombing and probing, and an unknown token makes `row` empty and the next line fail. Fix: rate limit per address and per source, respond identically whether or not the account exists, and handle unknown tokens with a clean error.
8. **The client sets the invoice total, unchecked** (`app/invoices.py:5-6`). `total_eur` is accepted as sent: negative, zero, absurdly large, or non-numeric values are not rejected, and money handled as a JSON number invites rounding errors. Fix: compute the total on the server from line items, or at minimum validate it as a positive amount in integer cents, and reject anything else.
9. **Paid status is set without checking amount, currency, or current state, and events are not deduplicated** (`app/payments.py:3-4`). Even a genuine provider event marks the invoice paid whatever was actually paid, a replayed event applies again, and refunds, failures, and chargebacks are ignored. Fix: match amount and currency to the invoice, record the provider event id and ignore repeats, only transition from `open`, and handle refund and failure events.
10. **The privacy page makes a false promise** (`web/privacy.html:1` against `app/analytics.py:2`). It says no data is shared with third parties while email addresses go to an analytics provider. With paying strangers, especially in the euro area, this is a legal and trust problem, not copy polish. Fix: name the provider and what is sent, or stop sending it; ideally both.
11. **Analytics sends email addresses it does not need** (`app/analytics.py:1-2`). Email is personal data; a pseudonymous user id would serve product analytics. Fix: drop the email, keep the minimum, set a retention period, and confirm the provider contract covers this processing.
12. **Account deletion does not delete the account's data** (`app/invoices.py:7-9`). Only the user row goes. Invoices are orphaned, reset tokens survive, analytics records remain, and the user is told `deleted`. It also ignores the opposite duty: tax law may require keeping issued invoices for years. Fix: define what is erased, what is anonymised, and what is retained under legal obligation, then implement and disclose exactly that, with a confirmation step before deletion.
13. **Backups have not succeeded for 30 days** (`ops/backups.md:1`). A month of paying users' invoices currently has no proven backup at all. Fix: get a successful backup now and find out why the nightly job has been failing.
14. **Restore has never been tested** (`ops/backups.md:1`). An untested backup is a hope, not a backup. Fix: restore into a scratch environment, verify invoices and users are intact, and repeat on a schedule.
15. **Nobody is alerted when backups fail** (`ops/backups.md:1`). That is how 30 days passed unnoticed. Fix: alert a named person on failure and on a missed run, and check the alert actually arrives.
16. **Malformed input crashes endpoints instead of returning errors** (`app/payments.py:2-4`, `app/invoices.py:2,5`, `app/auth.py:6-7`). Missing keys, a missing invoice, or a bad token raise exceptions rather than clean 4xx responses, which leaks stack behaviour and breaks provider webhook retries. Fix: validate inputs and return deliberate errors.
17. **No audit trail for money or security events** (absence across `app/payments.py`, `app/auth.py`, `app/invoices.py`). Nothing records who marked an invoice paid, reset a password, or deleted an account, so disputes and incidents cannot be reconstructed. Fix: append-only log of these events with time and actor.
18. **No tests and no operating documentation** (whole copy: 8 files, `README.md` is 2 lines). Every fix above is unverifiable and every future change is a gamble; there is also no deploy, rollback, or incident procedure. Fix: tests for the security boundaries first (forged webhook, other user's invoice, reused reset token, wrong amount), then a short runbook.
19. **There is no way to charge strangers in this code** (absence across the copy). No plans, checkout, subscription state, entitlement check, failed-payment handling, refund path, or receipts. Fix: build or integrate this deliberately, in the provider's test mode first, including what happens when a card fails or a user cancels.
20. **The legal and tax surface for selling is missing** (`web/privacy.html:1` is the only public legal text). No terms, refund policy, seller identity, tax or VAT treatment, or invoice content requirements for the countries served. Fix: get these settled for the actual jurisdictions before the first charge, not after the first complaint.

## What can wait

These are real but do not block a first charge once the defects above are closed: richer invoice features such as templates, reminders, and multi-currency; better analytics once it is privacy-clean; a status page; marketing pages beyond honest legal text; performance work, since nothing here suggests load problems; and cosmetic fixes such as giving `web/privacy.html` a full page structure. Do not let any of these displace the blockers.

## The bar for flipping to charge

Charge only when each of these is demonstrated, not asserted: a forged webhook is rejected; a signed webhook for the wrong amount does not mark an invoice paid; one user cannot fetch another's invoice; a reset link works once, briefly, and then never again; both production keys have been rotated and are absent from the repo; a backup taken after the fix has been restored successfully and a forced backup failure produced an alert; the privacy page matches the data flows; account deletion does what the page says; and one end-to-end test-mode purchase, cancellation, and refund has run clean. Then charge a small first cohort, watch the audit log and support inbox daily, and widen only after a clean week.

## Questions for the owner

1. Who is the payment provider, and does it sign webhooks? The fix for D1 and D9 depends on its exact scheme.
2. Are the keys in `config/production.py` real and current, who else has had this repo, and can both keys be rotated this week?
3. Do signup, login, and password storage exist outside this copy? If so, where, and how are passwords hashed?
4. Is there any login or ownership middleware in front of these functions that this copy does not show?
5. Who is the analytics provider, what contract covers it, and do you actually need email addresses in it?
6. Which countries will you sell to, and what is your tax and VAT position there? What must a legally valid invoice contain for your translators and their clients?
7. What is the pricing model: subscription, per invoice, or something else, and what is the refund policy?
8. How long must issued invoices be retained for tax purposes, and how do you want that reconciled with account deletion requests?
9. Where do backups live, are they encrypted and offsite, and who should receive failure alerts?
10. How many users and invoices exist today, and has anyone outside your control ever had access to the production database or this code?
