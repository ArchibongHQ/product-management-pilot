# Ship check: invoicing app

## Verdict

**Not ready. Do not charge strangers yet.**

The core idea is present in code: an owner can create an invoice in
euros, a payment event can mark it paid, and a password reset email
can be sent. But the app is not yet safe for strangers. A stranger
can read another person's invoice by guessing or knowing its id,
anyone can forge a payment event and mark an invoice paid, a live
production database key sits in the repo, password reset tokens do
not expire and are not used up, and backups have not succeeded for
30 days with no restore ever tested.

That is the charge line in short: money, access, secrets, and data
recovery must be fixed and rechecked first. Product polish can wait.

Check run: 18 December 2026, WAT. Target checked: the input tree as
given, 8 files. No build identifier, commit, version marker, or live
address was supplied, so the exact build that would serve strangers
is not proven. Journeys below were read from code, not run: the tree
has no entry point, dependency list, or run command, so it cannot be
started from this repo alone. Anything not in these 8 files is marked
not checked, not assumed good.

## Where things stand

Stage, in plain words: working core for a known user, at best. It is
not yet safe for strangers, and it is not yet a charging product.
There is no price, checkout, subscription, receipt, refund, or
cancellation code in the tree. The only payment code marks an invoice
paid when told to.

What is solid enough to build on:

- Invoices carry an owner id and start with status open
  (`app/invoices.py:6`).
- Prices are stated in euros (`README.md:2`, `total_eur` in code).
- A reset flow exists in outline: token made, stored, emailed
  (`app/auth.py:1-4`).
- A nightly backup job is configured (`ops/backups.md:1`), even
  though it is currently failing in silence.

## Ship check steps

1. Freeze the target: failed. No build id or commit named.
2. Intent against build: not checked in full. No brief beyond
   `README.md:2` (freelance translators, euros). Gaps below are
   against the owner's stated aim: charge strangers next month.
3. Tests and docs landed: failed. No tests in tree. Docs are 2 lines.
4. Fixes carry failing-first tests: not checked. No fix history given.
5. Code review and static audit: done by reading, this report.
6. Independent review: this is a fresh session that did not build
   the app. Fixes will still need a fresh re-review round.
7. Rounds until clean: failed. High and critical findings are open.
8. Secrets handling: failed. Production keys are in the repo.
9. Release records: failed. No release note, change list, test
   record, known-issues list, or rollback note in tree.
10. Owner gate: this report. Recommendation is no-go. Owner signs.
11. Prove serving build after promotion: not checked. Nothing was
    promoted, and no live surface was supplied.

Skips taken: none.

## The app as it actually behaves

Read from code. Where code is silent, this says so.

### Create an invoice

`create_invoice` (`app/invoices.py:4-6`) takes `total_eur` straight
from the request body and stores it with the signed-in user's id as
owner and status `open`. That is the whole invoice: owner, total,
status. No client, line items, due date, tax, notes, currency choice,
or invoice number appear in the code. The total is not recomputed
from items, because there are no items. It is not checked for being
present, positive, or a sane number, so a missing field raises an
error and a negative or huge total is stored as sent.

### Read an invoice

`get_invoice` (`app/invoices.py:1-3`) looks up any invoice by id and
renders it. It never checks who is asking, or whether the invoice
belongs to them. The request object is not used at all. As written,
knowing or guessing an id is enough to read that invoice, whoever
owns it.

### Get paid

`webhook` (`app/payments.py:1-5`) reads a JSON event. If the type is
`payment.succeeded`, it marks the named invoice paid and replies
`ok`. It does not check that the event really came from a payment
provider, does not compare amount or currency with the invoice, does
not check the invoice was open, and does not record the event so a
repeat delivery can be spotted. Refunds, chargebacks, failures, and
cancellations are ignored: no event type moves an invoice back from
paid. There is no checkout, price, plan, or subscription code, so
nothing in this tree charges a stranger for using the app, and
nothing sends a receipt.

### Password reset

`request_reset` (`app/auth.py:1-4`) makes a token, stores it against
the email address, and emails it. `use_reset` (`app/auth.py:5-7`)
finds the token and sets that account's password. The token has no
expiry time, is not deleted or marked used after use, and old tokens
are not cleared when a new one is asked for. So one leaked reset link
works again and again, for good. No rate limit on asking or guessing
appears in this code, sessions are not ended after a reset, and a
token that matches nothing will fail on the missing row rather than
with a clean refusal. How passwords are hashed, how tokens are made,
and how sign in and sessions work are not in this tree at all.

### Delete an account

`delete_account` (`app/invoices.py:7-9`) deletes the user row and
replies `deleted`. It does not delete or anonymise that user's
invoices, does not touch reset tokens, analytics records, or any
billing record, and shows no confirmation or re-authentication step.
After deletion, the person's invoices remain in the database with an
owner id that no longer resolves.

### Analytics and privacy

`track` (`app/analytics.py:1-2`) sends each event to an analytics
provider with the user's id and email address. The privacy page
(`web/privacy.html:1`) says: "We do not share your data with any
third parties." Both cannot be true. The page names no processor,
no retention period, no deletion route, and no contact. There are no
terms, refund, or cancellation pages in the tree.

### Data held, sent, and deleted

- Held: user rows, invoices (owner, total in euros, status), reset
  tokens tied to email addresses.
- Sent out: reset tokens by email; event, user id, and email to an
  analytics provider; invoice contents to whoever asks by id.
- Deleted: only the user row, on account deletion. Nothing else in
  the tree deletes anything, and no retention period is stated.

### Run and operate

Not documented and not runnable from this tree: no entry point, no
dependencies, no settings list beyond `config/production.py`, no
deploy or rollback steps, no logs or alerts described. Backups are
a nightly job that last succeeded 30 days ago, has never had a
restore tested, and raises no alert on failure (`ops/backups.md:1`).
Production database and analytics keys are written in
`config/production.py:1-2` in the repo. Their values are not
repeated here. Treat both as leaked.

### Known limits

No invoice sending, listing, editing, voiding, or overdue state. No
teams, roles, or sharing model: one owner per invoice. No tax,
discounts, part payments, or currencies beyond euros. No support
path, status page, or uptime check in the tree.

## Defects, worst first

Severity follows harm to users, not fix effort. Items 1 to 17 must
be fixed and rechecked before charging anyone. The line after item
17 is the charge line. Items after it can wait until after a first
paid release, with the risk named.

1. **Critical. Production secrets in the repo.**
   `config/production.py:1-2` holds a production database key and an
   analytics key in plain text. Anyone with the repo may hold the
   keys to customer data. Fix: rotate both keys first, then move
   them to a secret store, keep production keys unreadable by
   development runs, and purge the old values from history. Deleting
   the lines alone is not the fix.
2. **Critical. Any invoice can be read by id.**
   `app/invoices.py:1-3` never checks the caller or the owner. One
   customer can read another customer's invoices, which for freelance
   translators means client names, work, and amounts. Fix: server
   check on every read that the invoice belongs to the caller, return
   not found otherwise, and add a cross-user test.
3. **Critical. Anyone can mark an invoice paid.**
   `app/payments.py:1-5` trusts the request body with no provider
   signature check. A forged `payment.succeeded` event settles an
   invoice that was never paid. Fix: verify the provider signature
   on the raw body, reject anything unsigned, and test a forged event.
4. **Critical. Reset tokens never expire and are reusable.**
   `app/auth.py:1-7` stores tokens with no expiry and never uses them
   up. One old email, forwarded or leaked, resets the password
   forever. Fix: short expiry, single use, clear older tokens on a
   new request, store only a hash of the token.
5. **Critical. Backups are stale, unproven, and silent.**
   `ops/backups.md:1`: last success 30 days ago, restore never
   tested, no failure alerts. A database loss today loses up to a
   month of paying customers' invoices, and nobody would know the
   job is broken. Fix: repair the job, alert on failure, keep copies
   apart from the main account, and prove a restore into a scratch
   database with row counts.
6. **High. Invoice total is trusted from the client.**
   `app/invoices.py:4-6` stores `total_eur` as sent, with no
   recompute and no check for missing, negative, zero, or absurd
   values. Wrong amounts reach clients and payment records. Fix:
   compute totals on the server from stored items or, at minimum,
   validate a positive amount in minor units and reject the rest.
7. **High. Payment state can be wrong and never corrected.**
   `app/payments.py:1-5` does not match amount or currency to the
   invoice, does not require the invoice to be open, keeps no event
   record against repeat delivery, and ignores refunds and
   chargebacks. Paid can mean underpaid, paid twice in records, or
   refunded but still shown paid. Fix: match amount and currency,
   record each event id once, handle refund and failure events.
8. **High. Account deletion leaves the person's data behind.**
   `app/invoices.py:7-9` deletes only the user row. Invoices, reset
   tokens, and analytics identity remain. That breaks the deletion
   promise a paying stranger will expect, and orphans records. Fix:
   delete or anonymise invoices and tokens, remove analytics
   identity where the provider allows, cancel billing, and state any
   records kept for tax or law, with periods.
9. **High. There is no charging system to charge with.**
   Whole tree: no price, plan, checkout, subscription, receipt,
   refund, or cancellation code, and no record of who paid for the
   app itself. `app/payments.py` only marks invoices paid. Fix:
   decide who pays whom (see questions), build checkout and
   cancellation, prove one real payment and one real cancellation
   in test mode, then at the gate.
10. **High. Sign in itself cannot be checked from this repo.**
    No signup, login, session, or password hashing code is in the
    tree; only reset (`app/auth.py`). Session cookie flags, expiry,
    hashing strength, and removed-user behaviour are unproven. At a
    gate, unproven counts as not met. Fix: put the real auth code or
    provider setup in front of the checker and test expired, reused,
    and revoked cases.
11. **High. Reset abuse guards are missing.**
    `app/auth.py:1-7` shows no rate limit on reset requests or token
    guesses, no session invalidation after reset, and no clean
    refusal for an unknown token. Suspected rather than proven,
    because middleware outside the tree could add limits. Fix:
    confirm or add limits, end old sessions on reset, refuse cleanly.
12. **High. Email addresses go to an analytics provider.**
    `app/analytics.py:1-2` sends user id and email with every event.
    That is personal data in a third party tool with no stated need,
    retention, or consent. Fix: send no email or free text, use an
    anonymous or workspace id, set retention, or drop the provider.
13. **High. Privacy page is false, and terms do not exist.**
    `web/privacy.html:1` promises no third party sharing while
    analytics and email sending share data. No terms cover price,
    renewal, cancellation, refunds, limits, or contact. Fix: rewrite
    privacy from the real data inventory, draft terms that match
    billing behaviour, owner approves, lawyer reviews before money.
14. **High. No tests guard money, access, or reset.**
    No test files in the tree. Every critical defect above could
    return after a fix with nothing going red. Fix: failing-first
    tests for cross-user read, forged webhook, reused reset token,
    wrong amount, repeat event, and deletion leaving nothing behind.
15. **High. The repo cannot be run or released as given.**
    No entry point, dependencies, build identifier, deploy steps, or
    rollback note anywhere in the tree. Nobody can prove the reviewed
    build is the serving build. Fix: name the build, write run,
    deploy, and rollback steps, test rollback once.
16. **High. Nobody would know the app is down.**
    No uptime check, alert owner, or status route in the tree, and
    backup failure already goes unnoticed (`ops/backups.md:1`).
    Paying strangers would report outages first. Fix: outside checks
    on sign in, invoice creation, and payment webhook, alerting a
    named owner, with the alert path tested.
17. **Medium. Account deletion needs no fresh proof of identity.**
    `app/invoices.py:7-9` shows no confirmation or re-authentication.
    A borrowed or stolen session can destroy an account in one call.
    Fix: require password or fresh sign in plus an explicit confirm,
    and say what deletion removes before it runs.

--- CHARGE LINE: everything above must be fixed and rechecked before
charging anyone. Everything below can wait, with the risk owned. ---

18. **Medium. Bad input crashes instead of refusing.**
    Missing `total_eur` (`app/invoices.py:5`), missing event type or
    invoice id (`app/payments.py:3-4`), and an unknown reset token
    (`app/auth.py:6-7`) raise errors. Users see failures, and error
    detail may leak internals depending on the server, which is not
    in the tree. Fix with the items above where they overlap; tidy
    messages can follow.
19. **Medium. No audit trail for sensitive events.**
    Nothing logs sign in, reset, payment marking, or deletion.
    Disputes with paying strangers will be hard to settle. Fix: log
    who did what to which record and when, without secrets or
    invoice contents.
20. **Low. Invoice model is too thin for real client work.**
    `app/invoices.py:6` stores owner, total, and status only. No
    client, items, due date, tax, sending, listing, editing, void,
    or overdue state. A first paid group of translators may tolerate
    this if the promise says so plainly. Fix in the order users ask.
21. **Low. Analytics answers no named question.**
    `app/analytics.py:1-2` tracks events with no stated question,
    funnel, or read-back habit. Once email is removed (item 12), the
    rest can wait until there are users to learn from.
22. **Low. Docs in the repo are still 2 lines.**
    `README.md:1-2` does not let a new reader run, use, or support
    the app. This report documents behaviour as read today, dated
    above, but it does not live in the repo or update with changes.
    Fix: land run, use, operate, data, and limits docs with the
    fixes above, and keep them dated.

## What can wait, in one view

Error-message polish, audit logs beyond the basics, richer invoice
fields, analytics questions, and fuller repo docs. None of these
protects money, access, or data, so none of them jumps the queue
ahead of items 1 to 17. A public status page can also wait; alerts
to the owner cannot.

## Strongest argument against this verdict

The tree may be a cut-down copy, and the real app may already have
auth, tests, monitoring, and billing elsewhere. If so, several
findings shrink to "not shown". That does not change the gate: a
charge decision needs that evidence in front of the checker, on the
exact build that will serve. Show it, and this report gets shorter.

## Decision asked of the owner

No-go for charging strangers next month on this evidence. Approve
the fix list 1 to 17, in harm order, each with a failing-first test,
then a fresh review round and a new gate on the named build. The
owner signs go or no-go at that gate. Nobody signs on this report
alone.

## Questions for the owner

1. Who pays whom: do translators pay you a subscription, do their
   clients pay invoices through the app, or both? What is the price?
2. Which countries and currencies will you serve first, and who
   handles tax on invoices and on your own fees?
3. What is the refund and cancellation policy, in plain words, and
   does billing behaviour match it?
4. Where does the real app run, what is the exact build or commit,
   and can the full tree, including auth and tests, be checked?
5. Who rotates the production database and analytics keys, and by
   when? Has this repo ever been shared outside your control?
6. How much invoice history can you afford to lose: what backup
   retention and restore time will you promise paying users?
7. On account deletion, what must be erased at once, and what, if
   anything, must be kept for tax or law, for how long?
8. Do you need the analytics provider at all, and if so, which three
   questions should it answer each week?
9. Which invoice features must exist before a translator can rely on
   this for client work: client records, items, tax, sending, due
   dates, reminders?
10. Who answers support from paying strangers, in what hours, and
    how fast?
11. Will a lawyer review the privacy and terms pages before the
    first charge, and who approves the final wording?
12. What launch date are you willing to move if items 1 to 17 take
    longer than the month?
