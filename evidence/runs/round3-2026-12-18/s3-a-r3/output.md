# Ship check: invoicing app for freelance translators

## Verdict

**Verdict: not ready to charge strangers next month.** The supplied copy has
open paths to other people's invoices, unpaid invoices marked paid,
and production keys in the repo, and backups have not succeeded for
30 days. Those are money, access and data-loss faults, not polish.

Checked: the supplied fixture copy at
`evidence/fixtures/s3`, read only, on 18 December 2026. No build or
commit identifier was supplied, so this verdict covers that copy
only. This is an assessment, not a release decision. Prices are in
euros and the audience is freelance translators, per the README.

## Decisions for the owner

1. **Delay charging until every blocker below is fixed and tested.**
   Recommendation: keep any early users free and known to you while
   fixes land. Default if you stay silent: the no-go stands and no
   stranger is charged on this build.
2. **Pause analytics, or keep it and tell the truth about it.**
   Recommendation: stop sending email addresses to the analytics
   provider now, then rewrite the privacy page to name every
   provider that receives data. Default if you stay silent: analytics
   stays paused until the page and the code agree.
3. **Set the account-deletion rule before anyone pays.**
   Recommendation: delete or anonymise the person, and keep invoice
   records only where tax or accounting law requires it, with that
   rule written on the privacy page. Default if you stay silent: make
   no deletion promise to users until the rule exists.

## Blockers: fix before charging anyone

### 1. Critical, observed: production keys sit in the repo

`config/production.py` holds a database key and an analytics key as
plain text. Whether either key is live is unknown from the copy.
Treat both as live until rotation is proven. Deleting the lines is
not the fix, because repo history keeps them.

Fix: rotate both keys, move secrets to a secret store outside the
repo, purge them from history, and keep production keys where
development cannot read them.
Test: a secret scan of the repo and its history finds nothing, the
old keys are rejected, and the app starts in staging with injected
secrets only.

### 2. Critical, observed: any caller can read any invoice

`get_invoice` in `app/invoices.py` looks an invoice up by id and
renders it. It never checks who is asking or who owns the invoice.
A second translator who guesses or learns an id sees the first
translator's invoice.

Fix: require sign-in on the server and return the invoice only when
its owner matches the signed-in user. Answer not-found for other
people's invoices so ids cannot be probed.
Test: the owner can read the invoice, a second signed-in user and a
signed-out caller cannot, and both get the same not-found answer as
for a missing id.

### 3. Critical, observed: anyone can mark an invoice paid

`webhook` in `app/payments.py` trusts the JSON it receives. There is
no provider signature check, no amount or currency check, and no
record of processed events, so a forged or repeated
`payment.succeeded` message marks an invoice paid.

Fix: verify the payment provider signature on the raw request body,
check the amount and currency in euros against the invoice, and
store each event id so replays do nothing.
Test: a forged webhook is rejected, a genuine one marks the invoice
paid once, a replay changes nothing, and a wrong amount leaves the
invoice open.

### 4. High, observed: the client sets the invoice total

`create_invoice` in `app/invoices.py` stores `total_eur` exactly as
the browser sends it. Nothing recomputes it from line items, and
nothing rejects a negative, huge or non-numeric total.

Fix: compute the total on the server from line items and rates,
store money as integer cents, and validate every field.
Test: a tampered total is ignored or rejected, and negative, empty
and oversized inputs fail without creating an invoice.

### 5. High, observed: password reset tokens never expire in this code

`app/auth.py` stores a reset token, emails it, and later sets a new
password for whoever presents it. No expiry, no single-use removal
and no session invalidation is shown, and an unknown token will
crash on the missing row instead of failing cleanly.

Fix: store only a hash of the token, expire it within an hour,
delete it on first use, sign out other sessions after a reset, and
rate-limit reset requests with the same reply whether the email
exists or not.
Test: an expired token fails, a used token fails the second time, an
unknown token gets a clean error, and old sessions stop working.

### 6. Critical, observed: backups are stale and unproven

`ops/backups.md` says the nightly job is configured, the last
successful run was 30 days ago, a restore has never been tested,
and failure alerts do not exist. One bad deploy or disk fault can
take a month of paying users' invoices with it.

Fix: repair the job, alert on every failed run, and restore the
latest backup into an isolated copy to prove it works.
Test: a fresh backup completes, a forced failure raises an alert,
and the restored copy contains current users and invoices.

### 7. High, observed: the privacy page contradicts the code

`web/privacy.html` says no data is shared with third parties.
`app/analytics.py` sends each event with the user id and email
address to an analytics provider. Both cannot be true, and the
email address is more personal data than product measurement needs.

Fix: stop sending email addresses, list every provider that
receives data on the privacy page with what it receives and how
long it keeps it, and get local legal advice before strangers sign
up.
Test: captured analytics payloads contain no email address, and
every outbound provider call is named on the privacy page.

### 8. High, observed: account deletion orphans records

`delete_account` in `app/invoices.py` deletes the user row and
returns "deleted". Invoices, reset tokens and sessions are not
touched in the code shown, so records tied to the person can
survive the deletion they asked for.

Fix: apply the deletion rule from Decision 3 in one transaction,
revoke sessions and reset tokens, and offer an export before
deletion.
Test: after deletion the person cannot sign in or reset a password,
and invoices are deleted or anonymised exactly as the written rule
says.

### 9. High, observed in the supplied copy: no tests, terms or runbook

The supplied tree contains no tests, no terms of service, no
pricing, refund or cancellation terms, no support contact and no
operating runbook. Nothing proves the core journeys work, and a
paying stranger has no stated deal to accept.

Fix: add tests for sign-in, invoice ownership, payment webhooks,
password reset, deletion and backup restore. Write the terms,
price in euros, refund rule and support route, and a short runbook
for deploy, rollback and a failed backup. Add basic uptime and
error alerts so you learn the app is down before users do.
Test: the suite fails on the current code for blockers 2, 3 and 5,
passes after the fixes, and a fresh reader can run, deploy and roll
back from the runbook alone.

## Other findings

- Medium, observed: error paths crash instead of failing closed.
  Missing fields, invalid JSON, unknown invoice ids and unknown
  reset tokens raise errors in `app/invoices.py`, `app/payments.py`
  and `app/auth.py`. Fix with validation and clean not-found and
  bad-request replies, covered by the tests in blocker 9.
- Medium, inferred: invoice records may not meet translator
  invoicing needs. The code shown stores only owner, total and
  status. If that is the whole record, there is no client, line
  item, invoice number, issue date, due date or tax treatment.
  That assumption needs checking against the full app and local
  invoicing rules before charging.
- Low, observed: the README is two lines. It names the audience and
  currency and nothing else, so no new reader can run or support
  the app from it. The documentation below replaces it for this
  copy.

## Unknowns that could change the picture

These are not checked, because the supplied copy cannot prove them.
None of them softens the verdict, since the blockers stand on their
own. Each could add blockers.

- Sign-up, sign-in, password storage and session handling: no code
  supplied. Proof needed: the auth code and a live sign-in test.
- Checkout itself: no code shows how a stranger pays, what the
  price is, or how failed payments and refunds behave.
- Email delivery for reset messages and receipts: sending is
  assumed, arrival is unproven.
- Deployment, rollback, dependency versions, security headers and
  rate limiting: no records supplied.
- Whether the supplied tree is the whole app or an excerpt. Every
  absence above is an absence in this copy, stated that way.

## What can wait

- Growth features, referrals and marketing pages. Nobody should be
  recruited into an app that cannot yet protect an invoice.
- Richer analytics and reporting, once the privacy fix lands.
- Teams, roles and shared workspaces. One translator, one account
  is a fine first paid shape.
- Multi-currency support. Euros only matches the stated audience.
- A public status page, in-app agents and agent tool access. Basic
  alerts now, presentation later.
- Visual polish beyond clear, accessible core screens.

## Documentation: the app as it actually behaves

Written from reading the supplied code. The app was not run, so
journeys are documented as read, not as walked. This describes the
supplied copy dated 18 December 2026.

**What it is.** Invoicing for freelance translators, prices in
euros, per `README.md`. Nothing else is documented in the copy.

**Create an invoice.** `create_invoice` takes the total in euros
from the request, stores it with the signed-in user's id as owner
and status "open", and returns the stored record. No client, line
items, dates, tax or invoice number appear in this code.

**View an invoice.** `get_invoice` finds an invoice by id and
renders it. No sign-in or ownership check appears in this code.

**Pay an invoice.** A webhook receiving a `payment.succeeded` event
marks the named invoice paid and replies "ok". Any other event type
also replies "ok" and does nothing. No signature, amount or
currency check appears. How a payer reaches checkout is not in the
copy.

**Reset a password.** Requesting a reset stores a token against the
email address and emails the token. Presenting the token sets a new
password for that email address. No expiry or single-use step
appears.

**Delete an account.** The user row is deleted and the reply is
"deleted". Invoices and tokens are not touched in this code.

**Analytics.** Each tracked event is sent to an analytics provider
with the user id and email address, despite the privacy page saying
no data is shared with third parties.

**Backups.** A nightly job is configured. Last successful run: 30
days ago. Restore: never tested. Failure alerts: none.

**Not in the supplied copy.** Sign-up and sign-in screens, sending
an invoice to a client, listing or editing invoices, checkout and
pricing, exports, terms, support and deployment instructions. These
may exist elsewhere. A reader of this copy cannot find or run them.

## Appendix: how this check ran

Skills loaded: ship-check, document-app, code-review, static-audit.
Evidence for each: ship-check, because you asked for it;
document-app, because docs are missing and you asked for
documentation of actual behaviour; code-review and static-audit,
because payments, accounts, invoices, analytics, production config
and backups are all present in the copy.

Skills not loaded, with triggers: intended-vs-implemented, when a
written brief or promise exists to compare against;
independent-review, when fixes exist to re-review; release-gate and
shipping-artifacts, when a release candidate is being decided;
test-harness and derive-tests, when the blocker tests are written;
the app-stack domain skills for auth, database, legal pages,
environments, email and monitoring, one at a time as each fix
starts; product and pm-core skills, when pricing, segment and
launch choices follow the fixes.

Steps: triage done on the supplied copy. Intent comparison not
checked, no brief supplied. Tests and docs checked and found
missing. Code review and static audit done by reading, nothing
executed. Independent review, release records and owner gate not
run, because this is an assessment with no release candidate. Live
checks owed: key rotation proof, backup restore, email arrival,
checkout in the payment provider test mode, and the serving build
identifier once a candidate exists. No skips taken.

## Owner questions

1. Are the production keys in `config/production.py` live, and has
   either been rotated since it entered the repo? This decides
   whether rotation is urgent or already done. Default: both are
   treated as live and rotation happens first.
2. Is the supplied tree the whole app, or an excerpt with sign-up,
   checkout, tests and deployment records held elsewhere? This
   decides whether the unknowns above close or become findings.
   Default: only the supplied copy is assessed, as here.
3. What price in euros, refund rule and support promise do you want
   to offer strangers? This decides the terms in blocker 9.
   Default: no charging until those terms are written and agreed.
