# Ship check: invoicing app for freelance translators

## Verdict

Verdict: **not ready to charge strangers next month on this
evidence.** A small
working core exists, but the paths that guard money, accounts, and
other people's invoices are not yet trustworthy. Fix the blockers
below, prove each with a test, then recheck before taking payment.

Checked: the supplied fixture copy at `evidence/fixtures/s3` (8 files:
README, four app modules, production config, backup note, privacy
page), read only and not run, 18 December 2026. No build or commit
identifier was supplied, so this verdict covers that copy only. This
is an assessment, not a release decision: no release candidate,
test results, or deployment record was supplied. Prices are in euros
and the audience is freelance translators, per the README.

## Decisions for the owner

1. **Delay charging until the blockers are fixed and rechecked.**
   Recommendation: keep the next-month date only as a target for a
   small, capped first cohort after a clean recheck. Default if you
   stay silent: no stranger is charged on this copy.
2. **Treat the keys in the production config as live and rotate
   them.** Recommendation: rotate first, argue later. Default: they
   are treated as live until you prove they are dummy values that
   never worked anywhere.
3. **Stop sending email addresses to the analytics provider and
   correct the privacy page.** Recommendation: keep analytics only
   with a pseudonymous user id, or drop it for launch. Default:
   email leaves the analytics payload and the page is rewritten to
   match reality.
4. **Set the account-deletion rule for invoices before launch.**
   Recommendation: delete or anonymise personal data, and keep only
   the financial records the law in your country requires, for the
   period it requires. Default: nothing is promised to users until
   that rule is written down.
5. **Name the charging setup before any fix is called done.**
   Recommendation: one payment provider, one price, written refund
   and cancellation terms, and a support address. Default: these are
   assumed not to exist yet, because none appears in the copy.

## Blockers: must fix before charging anyone

### Critical

1. **Production secrets sit in the repo copy** (`config/production.py`,
   observed). A database key and an analytics key are stored as plain
   values in a config file. Whether either key is live, rotated, or
   already copied elsewhere is unknown from the copy, so both are
   treated as live.
   Fix: rotate both keys at the provider, move values into a secret
   store or environment injected at deploy time, purge them from
   repo history, and keep production values where development runs
   cannot read them.
   Test: a secret scan over the repo and its history finds no key
   values, the old keys are rejected by the provider, and the app
   starts with injected values and fails closed without them.

2. **Anyone can mark an invoice paid** (`app/payments.py`, observed).
   The webhook trusts the request body: a `payment.succeeded` event
   with any invoice id marks that invoice paid. There is no provider
   signature check, no amount or currency check against the invoice
   total in euros, no check that the invoice is still open, and no
   protection against the same event arriving twice.
   Fix: verify the provider signature on the raw body, confirm the
   paid amount and currency match the invoice, record each event id
   so replays do nothing, and allow only the open-to-paid move.
   Test: a forged event is rejected, a replayed genuine event
   changes nothing the second time, and a wrong-amount event does
   not mark the invoice paid.

3. **Any caller can read any invoice by id** (`app/invoices.py`,
   `get_invoice`, observed in the function). The invoice is fetched
   and rendered with no check that it belongs to the requesting
   user. A guard in routing code outside the copy could change this,
   and that is unknown, but nothing in the copy shows one.
   Fix: check ownership on the server for every invoice read, and
   answer other users' invoice ids as not found.
   Test: a second signed-in user requesting the first user's invoice
   id gets not found, and the owner still gets the invoice.

### High

4. **Password reset tokens never expire and can be reused**
   (`app/auth.py`, observed). A token is stored with the email
   address, sent by email, and accepted by lookup alone. The copy
   shows no expiry, no deletion after use, and no invalidation of
   older tokens, so one leaked reset email works forever. How strong
   `make_token()` is, and how passwords are hashed inside
   `set_password()`, is unknown from the copy.
   Fix: store only a hash of each token, expire it quickly, delete
   it on first use, invalidate all outstanding tokens when the
   password changes, rate-limit reset requests, and answer every
   reset request the same way whether the email exists or not.
   Test: an expired token fails, a used token fails the second
   time, and a token issued before a password change fails after it.

5. **The invoice total is trusted from the client**
   (`app/invoices.py`, `create_invoice`, observed). The total in
   euros is taken from the request as sent, with no server-side
   calculation and no validation in the copy. A tampered or broken
   client can create invoices for any amount, including amounts that
   make no sense.
   Fix: compute the total on the server from stored line items,
   hold money as whole cents, and reject missing, negative, or
   non-numeric amounts.
   Test: a request with a tampered total produces the server
   computed total or is rejected, and edge amounts around rounding
   in euros come out exact.

6. **Backups are configured but not working or proven**
   (`ops/backups.md`, observed). The nightly job last succeeded 30
   days ago, a restore has never been tested, and nobody is alerted
   when a backup fails. Charging strangers on top of this risks
   losing their invoices with no way back.
   Fix: repair the job, alert a named person on failure, write down
   how much data loss is acceptable, and run a restore into an
   isolated place.
   Test: a restored copy contains a known user and invoice, and a
   deliberately failed backup run produces an alert.

7. **The privacy page says the opposite of what the code does**
   (`web/privacy.html` against `app/analytics.py`, observed). The
   page says data is not shared with third parties, while analytics
   sends each event with the user id and the user's email address to
   an outside provider. Strangers will rely on that page.
   Fix: remove the email address from analytics events, name any
   remaining provider and what it receives on the privacy page, and
   state retention and deletion in plain words. This is a factual
   correction, not legal advice; have the final page checked against
   the law where you sell.
   Test: a captured analytics payload contains no email address,
   and every data flow in the code appears on the privacy page.

8. **Deleting an account orphans the user's data**
   (`app/invoices.py`, `delete_account`, observed). Only the user
   row is deleted. Invoices carrying the owner id, reset tokens,
   and analytics records are untouched in the copy, and no
   confirmation step is shown.
   Fix: apply the deletion rule from Decision 4 across invoices,
   tokens, sessions, and analytics, with a confirmation step before
   the irreversible part.
   Test: after deletion the user cannot sign in, old reset tokens
   fail, and remaining records match the written retention rule.

9. **There is no proof the app works and no way to run it from the
   copy** (observed absence in the 8 files). No tests, no run or
   deploy instructions, no dependency list, and no build identifier
   were supplied. Each blocker fix above therefore has nothing to
   regress against yet.
   Fix: add the blocker tests as the first test suite, write run,
   deploy, and rollback steps, and name the exact build a recheck
   covers.
   Test: a fresh reader starts the app from the written steps
   alone, and the suite fails when any blocker fix is reverted.

## The app as it actually behaves

Documented from the supplied copy, read and not run. Where the copy
is silent, this says so rather than guessing.

- **Purpose.** Working invoicing for freelance translators, prices
  in euros (`README.md`). That is the whole of the current docs.
- **Create invoice.** The signed-in user's id becomes the owner,
  the client supplies the total in euros, and the invoice is stored
  with status open (`app/invoices.py`). No client name, line items,
  invoice number, dates, or tax fields appear in this function.
- **View invoice.** An invoice is fetched by id and rendered, with
  no ownership check in the function (`app/invoices.py`).
- **Get paid.** A webhook event of type `payment.succeeded` marks
  the named invoice paid and answers ok; other event types also
  answer ok and change nothing (`app/payments.py`). No checkout,
  price, plan, or refund flow appears in the copy.
- **Reset password.** A token is made, stored against the email
  address, and emailed; presenting the token sets a new password
  for that email (`app/auth.py`). No expiry or single-use rule
  appears in the copy.
- **Delete account.** The user row is deleted and the answer is
  deleted (`app/invoices.py`). Nothing else is cleaned up in the
  copy.
- **Analytics.** Each tracked event is sent to an outside provider
  with the user id and email address (`app/analytics.py`).
- **Privacy page.** One line, promising no sharing with third
  parties (`web/privacy.html`). The analytics flow contradicts it.
- **Operations.** Nightly backups are configured, last succeeded 30
  days ago, restore never tested, no failure alerts
  (`ops/backups.md`). Production keys live in
  `config/production.py` as plain values.
- **Not in the copy, so unknown rather than absent:** sign-up and
  sign-in, sessions, password hashing, how invoices reach clients,
  sending or PDF output, pricing and checkout, terms and refunds,
  tax handling, support contact, hosting, monitoring, and logging.
  A stranger cannot be charged on unknowns in this list.

## What can wait

- Analytics beyond the privacy fix: funnels, dashboards, and growth
  measurement can wait until paying users exist.
- Product expansion: new segments, competitor work, pricing
  experiments, and roadmap planning can wait; the first cohort only
  needs invoicing that is safe.
- Polish: interface refinement, marketing pages, and extra
  integrations such as agent or API access can wait behind the
  blockers.
- Automation: richer monitoring, status pages, and alert tuning can
  follow launch, once backup failure alerts and basic uptime checks
  exist.

Waiting is for scope, not severity. A deadline can move the launch
date or shrink the first cohort; it does not lower what a blocker
does to users.

## Unknowns that could change the verdict

- Whether the config keys are live or dummy values, and whether
  they have ever been rotated (unknown; treated as live above).
- Whether code outside the copy guards invoice reads, verifies
  webhooks, or expires reset tokens (unknown; the copy shows none
  of these, and a recheck needs the full tree).
- Whether sign-up, checkout, terms, tax handling, tests, and
  monitoring exist outside the copy (unknown; assumed absent for
  the charging decision until shown).
- How passwords are hashed and how strong reset tokens are
  (unknown; both sit behind functions not supplied).

## Owner questions

1. Are the keys in `config/production.py` live values, and have
   they been rotated since entering the repo? Default: treated as
   live, rotation goes ahead; proof they are dummy values that
   never worked would drop Blocker 1 to a cleanup task.
2. Does code or records outside this copy already cover sign-up,
   checkout, terms and refunds, tax handling, tests, and
   monitoring? Default: assumed not to exist; showing them moves
   those items from unknown to checked.
3. Which payment provider, country, and tax setup will charging
   use? Default: no charging until named, because webhook checks
   and invoice fields depend on the answer.
4. What retention period must invoices be kept for after an account
   is deleted in your country? Default: Decision 4 applies, and
   nothing is promised to users until the period is written down.

## Appendix

Skills loaded: ship-check, document-app, code-review, static-audit.
Each for named evidence: ship-check (you asked for
it, and charging strangers is the line to judge); document-app (no
useful docs, and you asked for behaviour as built); code-review
(money, access, and deletion paths in four small modules);
static-audit (secrets, webhook trust, and data flows, read without
running the copy).

Skills not loaded, with their triggers: intended-vs-implemented
(loads when a brief or promise exists to compare against; only the
README line exists); independent-review (loads when blocker fixes
are ready to re-review); release-gate and shipping-artifacts (load
when a release candidate is actually being decided);
test-harness and derive-tests (load when the first test suite is
written); app-stack domain skills such as auth-production,
legal-pages, and database-production (load one at a time when a
specific blocker fix needs depth); product and pm-core skills (load
when pricing, segment, or launch planning is the question).

Steps: target frozen as the supplied copy, with no build identifier
(failed input, named in the verdict); intent compared only against
the README line (partial); tests and docs checked (absent, Blocker
9); code-review and static-audit run on the whole copy (done, by
reading); secrets checked (failed, Blocker 1); independent review,
release records, and owner sign-off not run, because this is an
assessment with no candidate to promote. No skips were agreed. Live
checks still owed after fixes: webhook signature against the real
provider, a backup restore, old keys rejected, and the serving
build matching the rechecked build.
