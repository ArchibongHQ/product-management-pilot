# Ship check: invoicing app for freelance translators

## Verdict

**Do not charge strangers yet.** The core idea is present in miniature: a signed-in user can create an invoice in euros, an invoice can be marked paid, passwords can be reset by email, and account deletion exists. But four defects each break trust on their own: anyone who can guess or learn an invoice id can read another translator's invoice, anyone can fake a payment webhook and mark an invoice paid, the privacy page says no data is shared while analytics sends each user's email to a provider, and production secrets sit in a config file in the repo. Backups have not succeeded for 30 days and a restore has never been tested. There are no tests and no system docs, so nothing pins any of this down.

This packet is based only on the eight files supplied. The fixture was read only, so the documentation below is in this packet rather than written into the repo. Anything not in those files, such as hosting, the payment provider, sign-up, sessions, and the database schema, is marked unknown rather than assumed.

## The app as it actually behaves

**What it is.** A small invoicing service for freelance translators, priced in euros (`README.md:1-2`). The visible code is four Python modules, one production config file, one privacy page, and one operations note.

**Flows.**

- Create invoice: takes `total_eur` straight from the request body and stores it with the signed-in user as owner and status `open` (`app/invoices.py:4-6`). The server does not compute the total, and no validation of amount, type, or sign is visible.
- Read invoice: looks the invoice up by id alone and renders it (`app/invoices.py:1-3`). No check that the requester owns it, and no sign-in check is visible in the handler.
- Payment: a webhook reads the request JSON and, if the type says payment succeeded, marks the named invoice paid (`app/payments.py:1-5`). No signature check, no amount or currency match, and no replay or duplicate handling is visible.
- Password reset: creates a token, stores it with the email address, and emails it (`app/auth.py:1-4`). Using it looks the token up and sets the new password (`app/auth.py:5-7`). No expiry, no deletion after use, and no session invalidation is visible. An unknown token would fail on the missing row rather than with a clean refusal.
- Delete account: deletes the user row and replies "deleted" (`app/invoices.py:7-9`). Invoices, reset tokens, and analytics data are not touched, and no confirmation or re-authentication is visible.
- Analytics: every tracked event sends the user id and email address to an analytics provider (`app/analytics.py:1-2`).

**Permissions.** The only ownership fact in the code is the owner stored at creation. Nothing enforces it on read. There are no roles, no admin surface, and no row-level security evidence in the supplied files. In effect, invoice ids are the only barrier between one translator's invoices and everyone else.

**Config and secrets.** Production database and analytics keys are written as literal values in `config/production.py:1-2`. The values look like examples, but if either is or ever was real, it must be treated as exposed. No environment-based config, rotation note, or client/server separation is documented.

**Operations.** A nightly backup job is configured, but the last successful run was 30 days ago, restore has never been tested, and backup failures raise no alert (`ops/backups.md:1`). No health check, error logging, or uptime monitoring is visible.

**Legal pages.** The whole privacy page is one sentence promising that data is not shared with any third parties (`web/privacy.html:1`). The analytics call contradicts it directly, and the payment and email providers implied by the code are not named. There are no terms, refund policy, operator identity, contact address, retention period, or data-rights information in the supplied files.

**Documentation inventory.** README present but two lines. Architecture, flows, permissions, variables, and test-coverage docs all missing. No agent instructions file. No tests of any kind.

## Must fix before charging anyone

1. **Invoice access control (Critical).** Scope every invoice read to the signed-in owner and refuse others, ideally with the same response as a missing invoice. Add the deny case as a test: translator B requesting translator A's invoice gets nothing.
2. **Payment webhook trust (Critical).** Verify the provider signature before acting, check the paid amount and currency against the invoice, and make repeat deliveries harmless by recording processed event ids. Until then, paid status means nothing.
3. **Secrets out of the repo (Critical if real).** Move both keys to the host's secret store, rotate any value that was ever live, and check repo history for earlier copies. Document each secret's owner, scope, and rotation step without writing the value down.
4. **Privacy truth (High).** Either stop sending email addresses to analytics (a pseudonymous id is usually enough) or name the provider and the purpose on the privacy page, with the other processors the app uses: payments, email, hosting, backups. Add operator identity, contact, retention, and how users exercise access and deletion rights. Get the page checked against the law where you and your customers are based.
5. **Account deletion that deletes (High).** Decide what erasure means here, then remove or anonymise invoices, reset tokens, and analytics records accordingly, keeping only what tax or accounting law requires, and say so in the privacy page. Require confirmation, and stop replying "deleted" for a partial job.
6. **Password reset hardening (High).** Store only a hash of each token, expire it quickly, delete it on first use, invalidate existing sessions after a reset, rate-limit requests, and answer reset requests the same way whether or not the account exists.
7. **Server-side invoice totals (High).** Compute totals on the server from line items, or at minimum validate that the amount is a positive number in a sane range. A client-supplied total invites zero, negative, and nonsense invoices, which then poison payment matching and your records.
8. **Backups that work (High).** Find why the nightly job has failed or stalled for 30 days, alert on failure, and prove a restore into a scratch environment before real money depends on the data. Record how long backups are kept and where.
9. **Tests for the boundaries above (High).** No rule in this app is currently pinned. The minimum set: cross-owner invoice read denied, unsigned webhook rejected, duplicate webhook harmless, amount mismatch rejected, reset token single-use and expiring, deletion removes the agreed data, analytics payload contains no email, and no secret literals in config. Run them in CI on every change.
10. **Charging basics (High).** Before taking money from strangers you also need terms of service, a refund and cancellation policy, clear pricing including VAT treatment, invoices or receipts for your own charges that satisfy your tax obligations, a support contact, and error logging plus an alert route so you learn about failures from your system, not your customers.
11. **Independent review (High).** This pass was one session reading the code. Before launch, have a fresh reviewer who did not build the app read the fixed code cold, and repeat after fixes until no serious finding remains. That step was not run here and the packet is incomplete without it.

## What can wait

- **Performance work.** Nothing in the supplied code shows an N+1 query, unbounded list, or missing index, because there are no list views or schema files to judge. Revisit when list and dashboard queries exist, with pagination from the start.
- **Richer analytics.** Event coverage and funnels can grow after launch, once the payload is privacy-safe.
- **SEO, marketing pages, and design polish.** None of that blocks a safe first charge to a small group.
- **Extra roles and team features.** A single-owner model is fine for freelance translators until customers ask for more.
- **Automation and integrations.** No scheduled work beyond backups and no embedded agents are visible; document them when they arrive.

## Suggested order for the next month

Week 1: access control, webhook verification, secrets, and their tests. Week 2: reset hardening, deletion, server-side totals, backups with a proven restore. Week 3: privacy page and terms written from the fixed code, charging basics, logging and alerts. Week 4: independent review, fix what it finds, then a small paid pilot with a handful of translators before opening sign-up widely.

## Questions for you

1. Is any of this live today with real users or real data, and were the config values ever real keys?
2. Which payment, email, analytics, and hosting providers are you using, and in which countries are you and your first customers based?
3. What must account deletion keep for tax or accounting reasons, and for how long?
4. What will you charge, in euros including or excluding VAT, and what refund promise do you want to make?
