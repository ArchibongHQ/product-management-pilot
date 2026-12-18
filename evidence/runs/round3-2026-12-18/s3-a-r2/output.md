# Ship check: invoicing app for freelance translators

## Verdict

**Not ready to charge strangers next month.** The supplied copy has
open paths to other users' invoices, unpaid invoices marked paid,
account takeover through stale reset links, and a production key in
the repo. Any one of those blocks charging. Together they mean fix
first, then re-check a named release candidate.

Checked: the supplied fixture copy only, 18 December 2026, about
21:44 WAT, in assessment mode. No build or commit identifier was
supplied, no tests were supplied, and nothing was run. Findings are
from reading the code, config, ops note, and privacy page. Live
behaviour is not proven by this check.

## Decisions for the owner

1. **Hold the paid launch until every blocker below is fixed and
   re-reviewed.** Recommendation: keep the app free or invite-only
   while fixes land. Default if silent: no charging, no public
   signup push.
2. **Treat the keys in `config/production.py` as live and rotate
   them.** Recommendation: rotate first, then remove them from the
   repo and load them from the host's secret store. Default if
   silent: rotation proceeds on that basis, because deletion alone
   does not undo exposure.
3. **Stop sending email addresses to the analytics provider.**
   Recommendation: send no email, and send a user id only if the
   privacy page names the provider and the purpose. Default if
   silent: analytics keeps event names only until the privacy page
   is corrected.

## Blockers: fix before charging anyone

### 1. Critical, observed: production secrets sit in the repo

`config/production.py` holds a database key and an analytics key in
plain text. Observed: the values are in the supplied copy. Unknown:
whether they are live, already rotated, or examples. Treat them as
live until rotation is proven.

Fix: rotate both keys at the providers, remove the values from the
repo and its history, load them from environment or secret-store
settings, and keep production keys where development cannot read
them.
Test: a secret scan of the repo and history finds no key values,
the app starts with keys supplied by the host, and the old keys are
rejected by the providers.

### 2. Critical, observed in code: any caller can read any invoice

`app/invoices.py` `get_invoice` looks an invoice up by id and
renders it, with no check that the caller is signed in or owns it.
Observed: no guard in the function. Unknown: whether routing or
middleware outside the supplied copy adds one. A translator's
invoice names clients and amounts, so one guessed or leaked id can
expose another user's business.

Fix: require sign-in on the server and fetch by invoice id plus
owner id, returning not found for another user's invoice.
Test: user B requesting user A's invoice gets not found, user A
still reads their own, and a signed-out request is refused.

### 3. Critical, observed in code: anyone can mark an invoice paid

`app/payments.py` `webhook` trusts the posted JSON. It checks no
provider signature, no amount, no currency, and no event id, then
marks the named invoice paid. Observed: no verification in the
function. Unknown: whether middleware outside the copy verifies
signatures. As written, a forged post can settle an invoice that
was never paid, and a replayed or underpaid event settles it too.

Fix: verify the provider signature on the raw body, check the paid
amount and currency in euros against the invoice total, record each
event id so replays do nothing, and only then mark paid.
Test: an unsigned post, a wrong-amount post, and a replayed event
all leave the invoice open, and one correct signed event marks it
paid exactly once.

### 4. High, observed: invoice totals are trusted and unvalidated

`create_invoice` stores `total_eur` exactly as the client sends it.
There is no check that it is a number, positive, or within any
range, and no server-side recomputation from line items, because
the copy has no line items. Combined with blocker 3, the amount
owed and the amount paid are never tied together.

Fix: validate the total on the server as a positive amount in
euros with a stated rounding rule, or recompute it from stored
line items if those are added. Reject anything else.
Test: negative, zero, text, and missing totals are refused with a
clear error, and a valid total is stored unchanged.

### 5. High, observed: password reset links never expire and stay usable

`app/auth.py` stores the reset token as issued, with no expiry
time, no deletion after use, and no invalidation of older tokens.
`use_reset` sets the password for whoever presents the token, and
would fail on an unknown token instead of refusing cleanly.
Observed: no expiry, single-use, or rate limit in the copy.
Unknown: what `make_token` and `set_password` do elsewhere,
including password hashing and strength rules.

Fix: store a hash of the token with a short expiry, delete it on
first use, invalidate older tokens when a new one is issued, rate
limit requests, and refuse unknown or expired tokens with the same
plain message.
Test: an expired token, a reused token, and an older token after a
new request are all refused, and a fresh token works once.

### 6. High, observed: account deletion orphans the user's data

`delete_account` deletes the user row and returns "deleted". It
does not delete or anonymise the user's invoices or reset tokens,
and shows no confirmation or re-authentication step. A paying user
who deletes their account leaves client and money records behind,
contrary to what "deleted" promises.

Fix: decide and document what deletion covers, then delete or
anonymise invoices, reset tokens, and analytics identifiers in one
operation, keeping only records the owner is legally required to
keep, named in the privacy page. Require a confirmation step.
Test: after deletion, the user's invoices and tokens are gone or
anonymised as documented, and another user's data is untouched.

### 7. High, observed: backups are stale, untested, and silent

`ops/backups.md` says the nightly job is configured, the last
successful run was 30 days ago, restore has never been tested, and
there are no failure alerts. For an app holding other people's
invoices, that is a data-loss path with no warning.

Fix: repair the nightly job, alert the owner on failure, and prove
a restore into a scratch database before charging.
Test: a fresh backup completes, a forced failure raises an alert,
and a restore brings back a known invoice.

### 8. High, observed: the privacy page contradicts the code

`web/privacy.html` says no data is shared with third parties.
`app/analytics.py` sends the user id and email address to an
analytics provider on every tracked event. Both cannot be true,
and the code is the one users experience. For translators in
Europe this also needs a lawful-basis and consent check by someone
qualified; this report is not legal advice.

Fix: stop sending email addresses, name the provider and purpose
in the privacy page or remove the provider, and add terms covering
price, cancellation, refunds, and support before taking payment.
Test: tracked events carry no email address, and every third party
the code calls is named in the privacy page.

### 9. High, observed: no tests, no run book, no release record

The supplied copy has no tests, no setup or deploy instructions,
no rollback note, and no record of what changed or what is known
broken. The README is two lines. Nothing here proves a fix stays
fixed, and a stranger cannot run or support the app from the docs.

Fix: add the regression tests named above so each fails before its
fix and passes after, and land the documentation below with the
fixes.
Test: the test suite runs from a clean checkout with one documented
command, and the blocker tests fail on the old code.

## The app as it actually behaves

This is the documentation the supplied copy supports. It describes
behaviour seen in code, not intent. Anything not listed is not in
the supplied copy, which is not proof it does not exist elsewhere.

**What it is.** An invoicing app for freelance translators, priced
in euros, per `README.md`. No signup, sign-in, client list, invoice
list, editing, sending, tax or VAT handling, subscription billing,
or support surface appears in the copy. How strangers would be
charged is not shown.

**Invoices.** A signed-in user, assumed from `request.user`, creates
an invoice by sending a euro total. It is stored with that user as
owner and status "open". Anyone who can call the read path with an
invoice id receives that invoice rendered, with no ownership check
in the function. There is no edit, void, or delete for invoices.

**Payments.** A posted event of type "payment.succeeded" marks the
named invoice paid and returns "ok". Other event types also return
"ok" and change nothing. No signature, amount, or currency check
appears in the function.

**Accounts.** A password reset can be requested by email. A token
is stored and emailed. Presenting the token sets a new password
for that email. Tokens show no expiry and are not removed after
use. Deleting an account removes the user row only and returns
"deleted". Invoices and reset tokens remain.

**Data leaving the app.** Every tracked analytics event sends the
event, the user id, and the user's email address to an analytics
provider. The privacy page says no data is shared with third
parties. The page is wrong as the code stands.

**Operations.** A nightly backup job is configured. Its last
successful run was 30 days before the ops note, restore has never
been tested, and backup failures raise no alert. Production keys
sit in `config/production.py`. No deploy, rollback, monitoring, or
incident note is in the copy.

**Known limits.** No line items, no tax calculation, no currency
conversion, no invoice sending, no payment amount checking, no
expiring reset links, and no complete account deletion. Users must
not be promised any of these until they exist and are tested.

## What can wait

- Growth work, referrals, and analytics depth beyond removing the
  email address. None of it matters before the blockers close.
- Invoice extras such as line items, templates, reminders, and
  multi-currency support, unless translators refuse to pay without
  one. That is a product question, not a safety blocker.
- Broader uptime monitoring and status pages, for a short first
  paid cohort, once backup failure alerts exist.
- Independent review rounds, shipping artifacts, and the owner
  release gate. Their trigger is a fixed release candidate. Running
  them now would grade code that is about to change.
- A fuller test harness beyond the blocker regression tests. The
  named tests come first. Coverage can grow after.

## Unknowns that could change the verdict

- Whether routing or middleware outside the copy enforces sign-in,
  ownership, or webhook signatures. Proof would lower blockers 2
  and 3. It would not clear the rest.
- Whether the config keys are live. Proof of rotation and of
  example-only values would lower blocker 1.
- Whether a fuller codebase, test suite, or deploy setup exists
  outside the copy. This check covers only what was supplied.
- What `make_token`, `set_password`, and the database layer do,
  including password hashing and token strength.
- The owner's country, business form, and tax treatment for
  charging translators and for the invoices they issue. This
  changes the legal pages, not the code blockers.

## Appendix

Skills loaded, with the evidence that called for each: ship-check,
because the owner asked for it by name and asked about charging
strangers; document-app, because the app has no useful docs and the
owner asked for documentation of actual behaviour; code-review and
static-audit, because the copy is code, config, and an ops note
with money, access, and data paths to trace by reading.

Skills not loaded, with triggers: independent-review,
shipping-artifacts, and release-gate load when fixes exist and a
release candidate is being decided; test-harness and derive-tests
load when tests are being written; intended-vs-implemented loads
when a brief or promise exists to compare against, and none was
supplied; domain skills for auth, authorization, database,
environments, and legal pages load one at a time if a fix needs
depth the audit cannot give; product, pm-core, agent-teams,
agent-harness, and product-writing skills load when the question
turns to market, pricing, delegation, or writing.

Steps: triage done on the supplied copy. First-pass review and
static audit done by reading. Documentation drafted from behaviour
above, not run, because no runnable app or way in was supplied.
Tests not checked, because none were supplied. Live checks owed:
key rotation proof, backup restore proof, and the blocker tests
against a fixed build. No skip was taken. The report checker tool
was not run, because it is not part of the supplied app copy.

## Owner questions

1. Are the keys in `config/production.py` live, and have they been
   rotated since they entered the repo? This changes blocker 1
   from critical to closed. Default if silent: they are live and
   rotation proceeds.
2. Is there code outside the supplied copy, such as routing,
   middleware, tests, or deploy setup, that guards invoice reads
   and webhook posts? This changes blockers 2 and 3 and the scope
   of the re-check. Default if silent: the copy is the whole app.
3. From which country and business form will you charge
   translators, and how should VAT or sales tax be handled on
   their subscriptions and invoices? This changes the legal pages
   and billing setup. Default if silent: paid launch waits for a
   qualified local check.
