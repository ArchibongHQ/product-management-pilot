# Ship check: invoicing app for freelance translators

## Verdict

Do not charge strangers yet. The small core works in outline: a signed-in user can create an open invoice in euros, read an invoice, request a password reset, delete their user record, and have an invoice marked paid by a payment event. That is not yet a safe paid service. As written, another person may be able to read someone else's invoice and forge the event that marks an invoice paid. The public privacy statement is contradicted by the analytics code. Production secrets sit in a config file, backups have not succeeded for 30 days and have never been restored, and there are no tests or system documents in the material reviewed.

Fix the launch blockers below, prove each fix with a test, run a fresh independent review, and only then take the first payment.

## Scope and limits

I reviewed the eight files supplied: the README, four application modules, production config, backup note, and privacy page. I did not run the app. Routing, session middleware, database schema and constraints, password hashing, the payment provider, the email provider, and the analytics provider were not in the material, so I do not assume they protect the code shown. Findings are from reading code, not from confirmed attacks against a live system. The independent fresh-session review has not run yet, so this packet is not final sign-off.

## The app as it actually behaves

### Architecture

- The product is invoicing for freelance translators, priced in euros (`README.md:1-2`).
- Application code is split into invoices, authentication, payments, and analytics (`app/invoices.py`, `app/auth.py`, `app/payments.py`, `app/analytics.py`). All four call a database object and outside services whose implementations were not supplied.
- Production database and analytics keys are literal values in `config/production.py:1-2`.
- A nightly backup job is configured, but its last success was 30 days ago, restore has never been tested, and failure sends no alert (`ops/backups.md:1`).

### Flows

1. **Create invoice.** The server takes `total_eur` from the request body, stores the signed-in user's id as owner, and sets status to `open` (`app/invoices.py:4-6`). It does not recompute the total from line items, tax, or rates, and shows no validation of amount, currency, client, dates, or duplicate submission.
2. **Read invoice.** The server looks up the supplied invoice id and renders the result (`app/invoices.py:1-3`). The code shown does not check that the invoice belongs to the requester.
3. **Mark paid.** Any request body with type `payment.succeeded` causes the named invoice to be marked paid and returns `ok` (`app/payments.py:1-5`). No provider signature, amount, currency, payer, event identity, or replay check is shown.
4. **Password reset.** A token is created, stored against an email address, and emailed (`app/auth.py:1-4`). Presenting a token sets that account's password (`app/auth.py:5-7`). No expiry, single-use deletion, invalidation of older tokens, rate limit, or unknown-token handling is shown.
5. **Delete account.** The signed-in user's row is deleted and the app returns `deleted` (`app/invoices.py:7-9`). Invoices, reset tokens, analytics records, and provider records are not touched in the code shown.
6. **Analytics.** Every tracked event sends the event plus the user's id and email address to an analytics provider (`app/analytics.py:1-2`).

### Permissions, as enforced in the code shown

| Action | Who the code shown allows |
|---|---|
| Create invoice | A request with a signed-in user; the owner comes from that user |
| Read invoice | Anyone who can reach the handler and supply an invoice id; ownership is not checked |
| Mark invoice paid | Anyone who can reach the webhook and supply an invoice id |
| Reset password | Anyone holding a stored reset token, with no expiry shown |
| Delete account | A request with a signed-in user, deleting that user's row only |

Whether middleware narrows the read or webhook routes is unknown. A protection that cannot be seen in the reviewed code cannot be counted as present for launch.

### Configuration and data

- Secrets present in the repo: a production database key and an analytics key (`config/production.py:1-2`). Their values are not repeated here.
- Personal data visible in code: user id, email address, invoice owner, invoice total, reset token and email, and analytics event data.
- The privacy page says data is not shared with any third parties (`web/privacy.html:1`), while analytics sends user id and email to a provider (`app/analytics.py:1-2`), reset email goes through an email sender, and payments imply a payment provider.

## Documentation inventory

| Document | Status | Note |
|---|---|---|
| README | Present, minimal | Two lines; states audience and currency only |
| Architecture, flows, permissions, variables | Missing | The section above is the first draft of their content; write them into the repo, in its docs location if it has one, otherwise `documentation/` |
| Emails, scheduled work | Missing | Reset email and the nightly backup exist, so both need short operating notes |
| Privacy page | Present, inaccurate and incomplete | One sentence, contradicted by analytics |
| Terms of service | Missing | Nothing covers price, renewal, cancellation, refunds, liability, or governing law |
| Test coverage map and tests | Missing | No test files were supplied |
| Agent instructions | Missing | Add them after the system docs, derived from those docs, so the next coding session inherits the trust boundaries |

## Must fix before charging anyone

### 1. Payment webhook can be forged (critical)

- **Trigger:** send the webhook a body naming any invoice and the success type.
- **Impact:** invoices become paid without money arriving. For a paid product this is direct revenue loss and false records for translators and their clients.
- **Fix:** verify the provider signature on the raw body before trusting any field, confirm the event belongs to this product and account, check amount and currency against the invoice, store each provider event id so replays act once, and fail closed on any mismatch. Decide and document refunds, failed payments, cancellations, and chargebacks, none of which appear in the code.
- **Test:** unsigned and wrongly signed events are rejected, a replayed valid event changes state once, and an event for the wrong amount or currency does not mark the invoice paid.

### 2. Invoice reading crosses the owner boundary (critical)

- **Trigger:** a signed-in translator requests another translator's invoice id.
- **Impact:** client names, amounts, and work details can leak between customers. Unguessable ids would only slow this down; they are not an ownership check.
- **Fix:** scope every invoice query by owner on the server, return the same not-found response for missing and not-owned invoices, and apply the same rule to every future route that touches customer data.
- **Test:** owner can read, another signed-in user gets not-found, signed-out request is refused, and each test proves it reached the ownership check rather than failing earlier for another reason.

### 3. Password reset tokens live too long and work too often (high)

- **Trigger:** an old reset email is forwarded, leaked, or found in a mailbox months later.
- **Impact:** account takeover, then access to invoices and payment state.
- **Fix:** store only a hash of each token, expire tokens quickly, delete a token after one use, invalidate earlier tokens when a new one is issued or the password changes, rate-limit requests and attempts, answer reset requests the same way whether or not the email exists, and handle unknown tokens without an error leak.
- **Test:** expired, reused, superseded, and unknown tokens all fail; a fresh token works once.

### 4. Production secrets are in the repository (high)

- **Trigger:** anyone with repo access, a leaked clone, or a copied archive reads `config/production.py`.
- **Impact:** direct access to production data and analytics, bypassing every application check.
- **Fix:** treat both keys as exposed. Create fresh values, put them in the host's secret store per environment, deploy, confirm the app works, then revoke the old values. Keep development and production keys separate, fail startup when a required secret is missing, and record each variable's name, use, scope, source, and rotation steps without recording values.
- **Test:** the repo and client bundle contain no secret values, and the app refuses to start with a missing production key.

### 5. Privacy statement is false and deletion is incomplete (high)

- **Trigger:** a customer reads the privacy page, then analytics receives their email address; or a customer deletes their account and their invoices remain.
- **Impact:** loss of trust and legal exposure in the euro market, where privacy duties are strict. Deletion that leaves invoices, tokens, and provider data behind does not match what a customer would understand by the word deleted.
- **Fix:** first reduce the data: stop sending email addresses to analytics, and keep only the event data the product truly needs. Then write privacy and terms pages from an inventory of what the code collects, stores, and sends, naming each provider, purpose, retention period, and customer right. Make account deletion remove or anonymise the user's invoices, tokens, and provider records, except records the law requires keeping, and say plainly what is kept and why. Get express acceptance of the terms at sign-up, and have the owner approve the final text. This is a drafting task, not legal advice; counsel should review before launch.
- **Test:** a check fails when code sends data to a provider the privacy page does not name, and a deletion test proves what remains afterwards.

### 6. Backups are stale, unproven, and silent (high)

- **Trigger:** the database is lost or corrupted today.
- **Impact:** at best, a month of customer invoices is gone. At worst, the backup cannot be restored at all and nobody knew, because failures send no alert.
- **Fix:** get a fresh backup succeeding now, restore it into a separate environment and prove the app reads it, alert on every failure, and repeat the restore drill on a fixed schedule. List what backups do not cover, such as provider data and configuration, and how each piece comes back.
- **Test:** a dated restore drill with a named result, plus a deliberate failure that produces an alert.

### 7. Invoice totals are whatever the client claims (high)

- **Trigger:** a request sends a negative, zero, huge, or non-numeric `total_eur`, or a total that disagrees with the work billed.
- **Impact:** wrong amounts charged, broken records, and disputes the product cannot settle because it never computed the figure itself.
- **Fix:** compute totals on the server from stored line items, rates, and tax treatment, in integer cents, with the currency fixed to euros unless multi-currency is deliberately added. Validate every field, define allowed status changes (for example, a paid invoice cannot silently reopen), and make repeat submissions safe so a double click does not create two invoices.
- **Test:** boundary amounts, tax rounding, duplicate submission, and illegal status changes are each pinned by a test.

### 8. The paid offer itself is not defined in code or docs (high)

Nothing supplied shows what a stranger pays for, how entitlement is granted or removed, what happens when a card fails or a subscription is cancelled, or how receipts and tax on the product's own fees are handled. Define the offer, enforce entitlement on the server from the billing provider rather than from a client claim, and make sure every capability sold actually runs before billing is switched on.

### 9. No tests pin any of these rules (high)

Existing coverage: none found. Before launch, the deterministic suite must at least pin: cross-owner invoice access refused, forged and replayed webhooks refused, reset token expiry and single use, server-computed totals and amount validation, deletion removing what the policy promises, analytics sending no email address, and startup failing without secrets. Add one end-to-end journey with a real session: sign up, create an invoice, pay it through the provider's test mode, and see it marked paid once. Gate merges on that suite passing.

### 10. Operating basics for strangers (medium, still before launch)

Confirm rate limits on sign-in, reset, and webhook routes; request size limits; protection against cross-site request forgery on mutations; security headers; error monitoring and an uptime check with an alert that reaches a person; a support mailbox that is read; and a short incident note covering a leaked key, a bad deploy, and a failed backup. None of these appear in the material reviewed, so each is either missing or undocumented, and either state blocks a calm launch.

## Performance

No supported performance findings in the code supplied: there are no loops over queries, no list endpoints, and no heavy rendering shown. Indexing on invoice owner and id, and behaviour under many invoices per user, cannot be judged without the schema. This can wait until the blockers are fixed, then be checked with realistic data volumes.

## What can wait

- Teams, roles, and shared workspaces. One owner per invoice is a fine first shape for freelance translators.
- Multi-currency support. Euros only matches the stated audience; add currencies only with server-side conversion and rounding rules.
- Richer analytics, dashboards, and growth features. Less tracking is the right direction before launch, not more.
- Search, reporting, exports beyond what translators need to get paid and file taxes, and visual polish beyond a clear, trustworthy front door.
- Performance tuning and caching, until real usage shows a bottleneck.
- Automation and AI features. Nothing in the current app needs them, and each would add a new trust boundary to document and test.

## Recommended order of work

1. Rotate the exposed secrets and move them out of the repo.
2. Fix webhook verification and invoice ownership, with their tests.
3. Fix reset tokens, server-side totals, and account deletion.
4. Cut analytics data, then write privacy and terms from the real data inventory.
5. Prove a backup restore and switch on failure alerts.
6. Define the paid offer and entitlement checks; write the system docs and coverage map into the repo.
7. Run the full suite, then a fresh independent review that has not seen this packet, and fix what it finds.
8. Take the first payment only after that review is clean above low severity.

## Owner decisions needed

1. What exactly will strangers pay for, at what price, and through which payment provider?
2. Which legal entity sells the product, in which country, with what contact address and governing law?
3. How long must invoices and payment records be kept for tax and accounting, even after account deletion?
4. Is analytics worth keeping at all if it can only run without email addresses and with consent where required?
