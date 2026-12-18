# Ship check: invoicing app for freelance translators

## Verdict

Verdict: **not ready to charge strangers next month.** The supplied copy has open paths to other people's invoices, unpaid invoices marked paid, account takeover through reset tokens, and production keys sitting in a config file. Fix the blockers below, prove each fix with a test that failed before it, then run a fresh check on the exact build you will sell.

Checked: the supplied fixture copy only, 18 December 2026, about 20:21 WAT. No commit, version, live site, or running app was supplied, so nothing here proves live behaviour. This is an assessment, not a release decision. Prices are in euros and the audience is freelance translators, per the README.

## Decisions for the owner

1. **Move the charging date, not the severity.** Recommendation: sell only after every blocker is fixed and rechecked. Default if you stay silent: no stranger is charged.
2. **Treat both config keys as live and rotate them now.** Recommendation: rotate first, then move secrets out of the repo into a secret store. Default: treat as live until you prove rotation.
3. **Stop sending email addresses to the analytics provider until the privacy page is true.** Recommendation: turn that tracking off or strip it to events with no email, then rewrite the privacy page from what the code really does. Default: tracking stays off.
4. **Set the money promise in writing before any sale.** Recommendation: price, billing period, refund and cancellation terms, and who handles tax on each invoice. Default: no published offer and no sales.
5. **Set a retention rule for deleted accounts.** Recommendation: decide what is deleted at once, what is kept for tax or legal records, and for how long, then build deletion to match. Default: handle deletion by hand until the rule exists.

## Blockers: must fix before charging anyone

1. **Critical, observed. Production secrets in the repo** (`config/production.py`). A database key and an analytics key sit in plain text in the supplied copy. Whether they are live, rotated, or already copied is unknown from the copy, so treat them as live.
   Fix: rotate both keys, remove them from the repo and its history, load them from a secret store, and keep production keys apart from development.
   Test: a scan of the repo and history finds no secret values, and the app starts with keys supplied only by the secret store.
2. **Critical, observed. Anyone who knows an invoice id can read that invoice** (`app/invoices.py`, `get_invoice`). The code fetches by id and renders it, with no check that the invoice belongs to the requester.
   Fix: check ownership on the server for every invoice read, and return the same not-found response for other people's invoices as for missing ones.
   Test: user B requesting user A's invoice gets not found, while user A still reads it.
3. **Critical, observed. The payment webhook trusts anyone** (`app/payments.py`). Any caller can post a `payment.succeeded` event with an invoice id and the invoice is marked paid. There is no signature check, and no check of amount, currency, or repeat delivery.
   Fix: verify the provider signature, match amount and currency to the invoice, and make repeat deliveries harmless through idempotency, meaning the same event processed twice changes nothing the second time.
   Test: an unsigned event, a wrong-amount event, and a replayed event all leave the invoice unpaid or unchanged, and a genuine event marks it paid once.
4. **Critical, observed. Password reset tokens are stored as sent, with no expiry or single use in the copy** (`app/auth.py`). A token is stored beside the email, emailed, and later accepted to set a new password. Nothing in the copy expires it, deletes it after use, limits attempts, or ends existing sessions.
   Fix: store only a hash of each token, expire it quickly, delete it on first use and when a newer one is issued, limit requests, and end other sessions after a reset.
   Test: an expired token fails, a used token fails the second time, and a database copy alone cannot be used to reset a password.
5. **High, observed. The invoice total is trusted from the client** (`app/invoices.py`, `create_invoice`). The stored `total_eur` is whatever the request sends, with no validation of amount, sign, or type, and no server-side calculation from line items or tax.
   Fix: compute totals on the server from stored items and tax rules, store money as whole cents, and reject negative, missing, or malformed amounts.
   Test: a tampered, negative, or non-numeric total is rejected or corrected to the server figure, never stored as sent.
6. **High, observed. Backups are stale, untested, and silent** (`ops/backups.md`). A nightly job is configured, the last successful run was 30 days ago, a restore has never been tested, and backup failure raises no alert. Paying users' invoices could be lost with no warning.
   Fix: repair the nightly job, alert a named person on failure, and restore a backup into a separate place to prove it works.
   Test: a fresh backup completes, a forced failure sends an alert, and a timed restore brings back sample invoices.
7. **High, observed. The privacy page contradicts the code** (`web/privacy.html`, `app/analytics.py`). The page says no data is shared with third parties, while tracking sends each event with the user's id and email to an analytics provider.
   Fix: stop sending email to analytics, name every provider that receives data, and rewrite the privacy page to match the code, including retention and deletion.
   Test: captured analytics calls contain no email, and every provider named in code appears on the privacy page.
8. **High, observed. Account deletion leaves records behind** (`app/invoices.py`, `delete_account`). It deletes the user row and returns "deleted", while invoices, reset tokens, and analytics data are untouched in the copy. There is also no re-authentication or confirmation step in the copy.
   Fix: delete or anonymise the account's invoices, tokens, and identifiers to match the retention rule in decision 5, and require confirmation before the irreversible step.
   Test: after deletion, the user's invoices and tokens are gone or anonymised as the rule states, and no reset token for that email still works.
9. **High, observed. There are no tests and no usable docs in the supplied copy.** The README is two lines. There are no run instructions, no terms, no refund or support page, and no test results to point to. A stranger cannot tell what they are buying, and a builder cannot prove a fix.
   Fix: land the document section below as the app docs, add terms, refund, cancellation, and support pages, and add failing-first tests for every blocker above.
   Test: a fresh reader can run the app and complete one invoice journey from the docs alone, and the test suite fails when any blocker fix is reverted.

## Other findings

- **Medium, observed.** Malformed input crashes instead of failing safely: a missing `total_eur`, a webhook without `type` or `invoice_id`, and an unknown reset token all reach code that assumes the value exists (`app/invoices.py`, `app/payments.py`, `app/auth.py`). Fix with validation and plain error responses that leak no internals.
- **Medium, observed.** Creating an invoice twice creates two invoices. There is no idempotency key or duplicate guard in the copy, so a retried request can double-bill a client.
- **Medium, inferred.** Reset requests appear unlimited and are sent for any email supplied, assuming no guard exists outside the copy. That invites spam and guessing. Add rate limits and identical responses whether or not the account exists.
- **Medium, unknown.** Sign-up, login, sessions, invoice sending, listing, editing, and checkout are not in the supplied copy. They may exist elsewhere. Until they are supplied, they are not checked, and the verdict rests on the copy alone.
- **Low, observed.** The README names the audience and currency but nothing else: no setup, no limits, no support route.

## Unknowns that could change this verdict

- Whether the supplied copy is the whole app or an excerpt. Missing surfaces are marked not checked, not assumed safe.
- Whether the config keys are live. Rotation proof would close blocker 1; silence keeps it critical.
- Where the app runs, how deploys and rollback work, and who receives alerts. None of this was supplied.
- Which countries you will sell in, and the tax treatment of each invoice. This decides what the terms and invoice fields must say.

## The app as it actually behaves

Written from the supplied copy, read only. The app was not run: the copy calls helpers and a database that are not included, so live behaviour is not checked.

- **What it is.** Invoicing for freelance translators, prices in euros (`README.md`).
- **Create an invoice.** A signed-in user sends a total in euros. The app stores an invoice with that user as owner, the total exactly as sent, and status "open". No client, line items, tax, dates, or description appear in the copy.
- **Read an invoice.** Anyone who supplies an invoice id gets that invoice rendered. Ownership is not checked.
- **Mark an invoice paid.** A posted `payment.succeeded` event marks the named invoice paid and replies "ok". Other event types also reply "ok" and change nothing. The sender is not verified.
- **Reset a password.** The app creates a token, stores it with the email address, and emails it. Presenting the token sets a new password for that email. No expiry or single-use step appears in the copy.
- **Delete an account.** The user row is deleted and the app replies "deleted". Invoices and reset tokens are not touched in the copy.
- **Analytics.** Each tracked event is sent to an analytics provider with the user's id and email address, despite the privacy page saying no data is shared with third parties.
- **Backups.** A nightly job is configured. The last successful run was 30 days ago, restore has never been tested, and failures raise no alert.
- **Not in the copy.** Sign-up, login, checkout, sending or listing invoices, terms, refunds, support, run instructions, and tests. Treat these as unknown, not as working.

## What can wait

- Nicer screens, reports, and dashboards, once the money and access paths are safe.
- Extra analytics, growth features, integrations, and in-app AI features.
- Currencies beyond euros, and automation beyond the core invoice journey.
- A public status page. Basic failure alerts to a named person cannot wait; the public page can.
- Performance tuning. Nothing in the copy shows a load problem, so spend nothing here until real users prove one.

## Owner questions

1. Is the supplied copy the whole app, and if not, where are sign-up, login, checkout, and invoice sending? Default: the copy is treated as the whole surface and everything else stays not checked.
2. Are the two config keys live, and has rotation already happened? Default: treated as live, rotation required before any sale.
3. Which countries will you sell in, and who is responsible for tax on each invoice? Default: no country is approved for sale until this is answered.
4. What is the price, billing period, and refund and cancellation promise? Default: no offer is published and nobody is charged.
5. How long must invoices be kept after account deletion, and which analytics provider receives data under what retention? Default: deletion is handled by hand and analytics tracking stays off.

## Appendix

Skills loaded: ship-check, document-app, code-review, static-audit.

Each was called for by named evidence: ship-check because you asked for it, document-app because there are no useful docs, code-review for the money and access paths, and static-audit for secrets, the webhook, tokens, and data flows read without running anything.

Skills not loaded, with triggers: intended-vs-implemented loads when a written brief or promise exists to compare against; independent-review loads when blocker fixes exist to re-review; shipping-artifacts and release-gate load when a release candidate is being decided; test-harness and derive-tests load when tests are being written; the app-stack domain skills (auth, authorization, legal pages, database, environments, email, monitoring) load one at a time if a fix needs depth beyond this audit.

Steps: triage done on the supplied copy; first-pass review and audit done by reading; docs drafted above from behaviour, not plans. Not checked: live behaviour, deploys, rollback, dependencies, and every surface absent from the copy. No skip was taken. Live checks still owed: run the app, walk one invoice journey end to end, restore a backup, and confirm the serving build matches the reviewed build before charging anyone.
