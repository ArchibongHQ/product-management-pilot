# Ship check: invoicing app for freelance translators

## Verdict

**No-go for charging strangers next month on the code reviewed.** The basic shape is there, but four defects can each lose money or expose another customer's invoices, the privacy page says the opposite of what the code does, production keys sit in a config file, and backups have not succeeded for 30 days with no restore ever tested. All of that is fixable in a month. The launch blockers below are the work. Everything under "Can wait" can genuinely wait.

Scope and limits: I read every file in the supplied tree (8 files, 29 lines). It is read-only, so the system documentation is in this packet rather than committed as separate docs, and no agent instruction file was created. Routes, framework, database schema, sign-up, login, sessions, checkout creation, and invoice rendering are not in the tree, so anything depending on them is marked unverified rather than assumed safe or broken. No fresh independent reviewer ran in this pass, so that step is still owed before launch. Findings are from reading code, not from confirmed exploits.

## The app as it actually behaves

### Architecture

A small Python invoicing service for freelance translators, priced in euros (`README.md:1-2`). Four modules: password reset (`app/auth.py`), invoices and account deletion (`app/invoices.py`), a payment webhook (`app/payments.py`), and analytics (`app/analytics.py`). Production keys are constants in `config/production.py`. A nightly backup job is configured (`ops/backups.md:1`). The only public legal page in scope is a one-line privacy statement (`web/privacy.html:1`). There are no tests, no system docs, and no coverage map in the tree.

Trust boundaries: browser to server (invoice create, read, account delete), email to user (reset token), payment provider to server (webhook), server to analytics provider (event, user id, and email), and server to database. Two of those crossings are currently unauthenticated or unchecked: the webhook and the invoice read.

### Flows

- Create invoice: a signed-in user posts a total; the server stores it with the owner taken from the session and status `open` (`app/invoices.py:4-6`). The total itself comes from the client, unchecked.
- Read invoice: anyone who reaches the handler with an invoice id gets that invoice rendered. No owner check exists (`app/invoices.py:1-3`).
- Password reset: a token is created, stored against an email address, and emailed (`app/auth.py:1-4`). Presenting the token sets a new password for that email (`app/auth.py:5-7`). No expiry, single-use invalidation, or session revocation is shown.
- Payment: a webhook event of type `payment.succeeded` marks the named invoice paid and always replies `ok` (`app/payments.py:1-5`). No signature, amount, currency, or state check is shown.
- Delete account: the user row is deleted and the handler replies `deleted` (`app/invoices.py:7-9`). Invoices, reset tokens, and analytics data are untouched.
- Analytics: every tracked event sends the event name, user id, and email address to an outside provider (`app/analytics.py:1-2`).
- Backups: a nightly job exists, last succeeded 30 days ago, has never had a restore tested, and raises no alert on failure (`ops/backups.md:1`).

### Permissions, as enforced in code

| Resource | Create | Read | Delete |
|---|---|---|---|
| Invoice | Signed-in user, owner set from session | No check shown; id alone is enough | Not present |
| Account | Sign-up not in scope | Not present | Signed-in user deletes own row; no re-authentication shown |
| Invoice paid status | Anyone who can post to the webhook | n/a | n/a |
| Password | Anyone holding a reset token, apparently without expiry | n/a | n/a |

There are no roles, teams, or admin surface in scope. Scope is derived from the session only at invoice creation. Everywhere else, possession of an id or token is the whole check.

### Configuration and secrets

`config/production.py:1-2` holds a production database key and an analytics key as literal values in the tree. I am not reproducing them here. Treat both as exposed: anyone with the code has them, and removing the lines later does not unshare them. No other variables, and no evidence of a secret manager or per-environment separation, appear in scope.

### Conditional areas

Email exists only as the reset send; provider, templates, retry, and failure visibility are not in scope. Scheduled work exists only as the backup job. No SEO surface, embedded agent, or automation beyond the webhook is present. No list views exist in scope, so the performance pass found no N+1 queries, waterfalls, or over-fetching to report; schema and indexes were not available to check, and caching is not warranted at this size.

## Must fix before charging anyone

### 1. Critical: any invoice can be read by id

`get_invoice` loads by id and renders, with no comparison to the signed-in user (`app/invoices.py:1-3`), while creation correctly stamps the owner (`app/invoices.py:6`). A stranger who guesses or learns an id reads another translator's invoice: client, amounts, and whatever else the record holds. Fix: filter the lookup by owner and return the same not-found response for missing and foreign invoices. Add the deny test first.

### 2. Critical: the payment webhook trusts anyone

The handler marks an invoice paid on the word of an unsigned request body (`app/payments.py:2-4`). Anyone can post a forged `payment.succeeded` event and settle invoices for free, repeatedly, including after a refund or void, because there is no state guard either. The amount and currency are never compared with the invoice, so even a genuine event for a smaller payment settles the full total. Fix: verify the provider signature on the raw body, check amount and currency against the stored invoice, accept only valid state transitions, record the provider event id so replays are no-ops, and stop replying `ok` to events that matched nothing.

### 3. High: reset tokens appear to live forever and work more than once

The token is stored as presented, with no expiry, no deletion after use, and no revocation of existing sessions (`app/auth.py:3-7`). A leaked or old email remains a standing key to the account, and an unknown token likely crashes on the missing row instead of failing cleanly. Requesting a reset has no visible rate limit, so the endpoint can be used to spam an address. Fix: store only a hash, expire within an hour, invalidate on first use and on password change, revoke sessions, rate-limit requests, and answer identically whether or not the email exists.

### 4. High: production secrets are in the code

Rotate the database and analytics keys now, move them to environment or secret-manager storage, and scan history and every clone or backup of the tree for copies. Rotation is the fix; deletion alone is not.

### 5. High: the privacy page is false, and analytics sends email addresses out

The page promises no sharing with third parties (`web/privacy.html:1`) while the code sends each user's email to an analytics provider (`app/analytics.py:2`). Before charging, either stop sending the email (user id alone is usually enough) or name the provider and purpose honestly. The page also lacks the basics a paying customer in Europe is entitled to: who operates the service, lawful basis per purpose, processors, retention, rights and how to exercise them, and how changes are announced. A test should pin the published processor list to the providers the code actually calls, so this cannot drift again silently.

### 6. High: backups are failing silently and restores are unproven

Thirty days without a successful backup, no failure alert, and no restore test (`ops/backups.md:1`) means a database loss today is likely unrecoverable, and you would find out from customers. Fix the job, alert on failure to a channel you actually read, and do one full restore into a scratch environment before launch. Repeat the restore test on a schedule.

### 7. High: the client sets the invoice total

The stored total is whatever the request claims (`app/invoices.py:5-6`): negative, zero, a string, or a float with rounding drift are all accepted as far as this code shows, and nothing ties the total to line items, VAT treatment, or an invoice number. For translators billing in euros, the server must compute the total from line items in integer cents, apply the VAT rule that fits the seller and buyer, and assign sequential numbering where the seller's country requires it. Reject anything else at the boundary.

### 8. Medium: account deletion leaves the data behind

Deleting the user row leaves invoices, reset tokens, and analytics records in place (`app/invoices.py:7-9`), with no confirmation or re-authentication shown. Decide what deletion means against tax-record retention duties, which may require keeping issued invoices while removing the personal data around them. Then implement that decision in one transaction, invalidate tokens and sessions, and offer an export before deletion.

### 9. Medium: nothing is tested, and the boundary rules are exactly the untested ones

There are no tests in the tree. Before launch, pin at least these rules with automated tests, each with its deny case: foreign invoice read is refused; unsigned or wrong-amount webhook changes nothing; replayed webhook is a no-op; expired and reused reset tokens are refused; negative and non-numeric totals are refused and the server-computed total wins; deletion removes or anonymises what the policy says; the privacy processor list matches the code. Run them in CI and gate merges on green. A guarded live test against the payment provider's test mode should cover one real signed webhook end to end.

### 10. Medium: the commercial basics are missing from scope

Nothing in the tree shows terms of service, pricing and whether it includes VAT, refund and cancellation rules, operator identity and VAT number, or a support contact. Charging strangers without those published, and without a mailbox that demonstrably receives mail, invites chargebacks and regulator attention. These need your facts, listed at the end.

### Unverified, must confirm before launch

Sign-up, password hashing, session handling, login rate limiting, email verification, checkout creation, invoice PDF or email delivery, logging of auth failures and access denials, uptime monitoring, and error alerting are absent from the tree. Absent from the tree is not the same as absent from the product, but none of it can be signed off until it is read. The independent fresh-reviewer pass is also still owed; this packet is one reader's work.

What is already sound: ownership is stamped from the session at creation rather than trusted from the client, status is set by the server, the reset token travels by email rather than in a response, and a backup job at least exists to be repaired.

## Can wait

- Performance work: no list views, loops over queries, or hot paths appear in scope. Add pagination and an owner-plus-status index when list views arrive; caching has no case yet.
- Multi-currency, teams and roles, admin tooling, and richer analytics. Euros and single-user accounts match the stated audience. Removing the email from analytics cannot wait; expanding analytics can.
- SEO, marketing pages, and growth features. They do not reduce launch risk.
- Fancier email templates and a second monitoring location. One working alert route now, polish later.
- Refactoring the module layout. It is small and readable; the defects are missing checks, not structure.

## Suggested order for the month

Week 1: rotate secrets, fix the invoice read, verify the webhook, fix token lifecycle, each with its deny test. Week 2: server-computed totals with VAT and numbering, deletion semantics, backup repair plus restore drill and alerting. Week 3: privacy and terms from your facts, processor-list test, commercial pages, support mailbox proof. Week 4: confirm the unverified list, run the independent review, fix what it finds, then a small paid pilot before open sign-up.

## Owner questions

1. Which country is the operating business established in, and what are its legal name, VAT number, and support email?
2. Which payment provider and analytics provider are in use, on which plans and regions, and have you accepted their data processing agreements?
3. What is the price, does it include VAT, and what refund and cancellation terms do you want to offer?
4. How long must issued invoices be retained for tax purposes in your country, and what should account deletion remove immediately versus anonymise?
5. Where do sign-up, login, sessions, and checkout live, so those paths can be reviewed before launch?
