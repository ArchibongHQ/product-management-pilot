# Ship check: invoicing app, before charging strangers

Skills loaded: ship-check, document-app, code-review, static-audit, legal-pages, database-production.

## Verdict

**Not ready. Do not charge strangers yet.**

The copy shows a small working core: create an invoice, view an invoice, mark it paid from a payment event, reset a password, delete an account, and send analytics events. It also shows open paths around other people's invoices, forged payment events, reusable password reset tokens, production keys in a config file, a privacy page that contradicts the analytics code, and backups that have not succeeded in 30 days with no restore test and no failure alerts.

Some of those paths could be guarded by code that was not supplied, such as login middleware, a payment gateway check in front of the webhook, or a secret store that replaces the config file at deploy time. This report marks that split on every finding. What the copy shows is stated plainly. What the copy cannot show is listed as unknown, with the proof that would settle it. The verdict stands until the owner supplies that proof or the fixes land and a fresh check passes on a frozen build.

Build checked: the supplied copy at `input/`, 8 files, read only, nothing run, nothing changed. No build identifier, commit, version marker, deploy record, or test result was supplied. Check date: 18 December 2026, evening, Nigerian time. Any change to the app restarts this check for the parts it touches.

## How this check was routed

Triage first, from the copy alone. Surfaces present: invoice code, password reset code, a payment webhook, analytics, production config, a backups note, a privacy page, and a two-line README. No tests, no terms page, no login or signup code, no checkout code, no deploy or rollback record, and no dependency list were in the copy.

Loaded for the first pass, each for named evidence:

- ship-check: the owner asked for it by name, to judge readiness to charge strangers.
- document-app: the owner said there are no useful docs and asked for the app documented as it actually behaves.
- code-review: money, access, and account deletion paths need a defect read before strangers pay.
- static-audit: the code was supplied without a running app, so the audit is by reading, with live checks named as owed.
- legal-pages: a privacy page exists and the analytics code sends personal data to a third party, so the page must be checked against the code.
- database-production: the backups note shows a stale backup, no restore test, and no alerts.

Not loaded, with the trigger that would load each:

- ai-shipping: derive-tests (when fix tests are being written), independent-review (when fixes exist to re-review, or a release candidate is ready to clear), intended-vs-implemented (when a written brief or customer promise exists to compare against; none was supplied beyond the README), release-gate (when an actual go or no-go decision is being signed), shipping-artifacts (when release records are being gathered for that decision), test-harness (when a test setup exists and needs repair, or tests are green while defects remain).
- app-stack: app-lifecycle (launch stage planning beyond this check), auth-production (when the reset and session fixes are being built), embedded-agents (if an in-app AI feature is added), environments (when production and development config and secrets are being separated), mcp-server (if app actions are exposed to agents), product-analytics (when analytics is redesigned around consent and data minimisation), saas-authorization (when per-owner record access rules are being designed and tested), transactional-email (when reset and receipt email is being made reliable), ui-design (when screens are being designed; no screens were supplied), uptime-monitoring (when checks and alerts are being set up).
- agent-harness: agent-instructions (writing the file every agent session reads), flight-deck (a live status board for the fix programme), guardrail-hooks (turning hard rules into blocking hooks), handover (end-of-session note), retro (session learnings into setup changes), windows-agent-shell (Windows shell traps; nothing here suggests Windows).
- agent-teams: delegation (handing a named slice to another agent session).
- product: beachhead-segment, competitor-analysis, growth-loops, market-segments, propose, start-here, value-curve, value-proposition (all load when the question turns to who to sell to, rivals, growth, or the offer; the owner asked whether the app is safe to charge for, not whether the offer is right).
- product-writing: product-writing (briefs, release notes, and support replies written from a fact ledger; this report is the fact ledger, not yet a customer document).

The five-sibling budget held for this pass. The findings below name the next skills by trigger rather than loading them now.

## Ship-check steps, one line each

1. Freeze the target: failed. No build identifier was supplied, so this check covers the copy as read, not a named release.
2. Compare intent and build: not checked in full. No brief or promise was supplied. The README claim was compared with the code in the documentation section below.
3. Tests and docs landed with the change: failed. No tests and no useful docs are in the copy.
4. Every fix carries a test that failed before the fix: not checked. There are no fixes and no tests yet. This becomes a must for the fix round.
5. Code review and static audit on the touched surface: done by reading, findings below. The whole supplied surface was read; it is small.
6. Independent review by a fresh reviewer: not checked. Trigger: fixes landed, or a release candidate exists.
7. Repeat review until clean above low severity: not checked. It follows step 6.
8. Secrets handling: failed. Production key values sit in `config/production.py`. Whether they are live is unknown. See finding C1.
9. Release records: not checked. Trigger: a release is actually being decided.
10. Owner go or no-go through release-gate: not checked. This report asks for a decision below, but it is not the signed gate.
11. Prove the serving build is the reviewed build: not checked. Nothing has been promoted, and no live surface was supplied.

Skips taken: none. The one allowed skip, a wording-only change with owner agreement, was not used.

## The app as it actually behaves

This section is the documentation the owner asked for, written from the code as supplied. The app was read, not run, because no running app, setup instructions, or way in was supplied. Where behaviour depends on code outside the copy, that is said.

### Start here

An invoicing app for freelance translators, with prices in euros (`README.md`). A signed-in user creates an invoice with a total in euros. The invoice starts with status open. A payment event can mark it paid. Anyone holding an invoice identifier can ask the app to render that invoice, as far as the supplied code shows. A user can request a password reset by email and can delete their account. The app sends analytics events, including the user's email address, to an analytics provider.

### Journeys, as built

- Create invoice (`app/invoices.py`, `create_invoice`): takes `total_eur` from the request body exactly as sent, stores it with the signed-in user's id as owner and status open, and returns the stored record. No line items, client name, due date, tax, invoice number, or currency choice appear in the copy. The total is not recomputed or checked in this code.
- View invoice (`app/invoices.py`, `get_invoice`): looks the invoice up by the identifier in the request and renders it. This code does not check that the viewer owns the invoice, or that anyone is signed in. Any such check would have to live in code that was not supplied.
- Mark paid (`app/payments.py`, `webhook`): reads the request body as an event. If the event type is `payment.succeeded`, it marks the invoice named in the event as paid and replies ok. This code does not verify a signature, check the amount or currency, check the invoice was open, or guard against the same event arriving twice.
- Password reset (`app/auth.py`): `request_reset` makes a token, stores it with the email address, and emails the token to that address. `use_reset` looks the token up and sets a new password for the stored email. This code sets no expiry, does not delete or disable the token after use, and does not handle a token that is not found. How strong the token is depends on `make_token`, which was not supplied.
- Delete account (`app/invoices.py`, `delete_account`): deletes the user record for the signed-in user and replies deleted. This code does not delete or anonymise the user's invoices or reset tokens, revoke sessions, ask for confirmation, or offer an export first.
- Analytics (`app/analytics.py`, `track`): sends the event, the user id, and the user's email address to an analytics provider. Which events, how often, and with what consent is not in the copy.

### Data notes

- Collected and stored, as far as the copy shows: user records, invoice owner and euro total and status, password reset tokens tied to email addresses.
- Sent to third parties: analytics events with user id and email to an analytics provider. A payment provider is implied by the webhook, but no provider code, name, or checkout flow is in the copy. Email is sent for password resets; the sending service is not named.
- Deleted: the user record only, on account deletion. Invoice and token deletion is not shown.
- The privacy page (`web/privacy.html`) says, in full: "We do not share your data with any third parties." That sentence contradicts the analytics code. See finding H2.

### Operate it

- Run it: unknown. No setup, start command, settings list, or dependency list was supplied. A new reader cannot run this app from the copy.
- Backups (`ops/backups.md`): a nightly job is configured. Last successful run: 30 days ago. Restore tested: never. Alerts on backup failure: none. Retention, backup location, and encryption are not stated.
- Deploy, rollback, logs, monitoring, and support process: not in the copy. Unknown.

### Known limits, stated plainly

No signup, login, session, checkout, subscription, refund, cancellation, receipt, invoice sending, invoice editing, or invoice list code is in the copy. Those may exist elsewhere; from this copy they are unknown, not absent from the real app. What is certain is narrower: this copy cannot prove them, and strangers should not be charged on unproven paths.

Intent gaps worth the owner's eye: the README promises working invoicing for freelance translators. The code proves a thinner thing: one euro total per invoice, open then paid, with no client, tax, or numbering detail. If translators need those to bill legally in their country, the gap is a product decision, not a defect this report can settle. The privacy sentence is the sharper gap: the page promises no sharing, the code shares email addresses with a provider. One of them must change before strangers sign up.

## Findings, worst first

Severity follows user harm. Certainty is one of observed (seen in the copy, with the place to open), inferred (true if a stated assumption holds), or unknown (the copy cannot prove it either way, and the proof needed is named).

### Critical

**C1. Production keys sit in a config file in the repo copy. Severity: critical. Certainty: observed that key values are present in `config/production.py` (a database key and an analytics key); unknown whether either value is live, rotated, a placeholder, or already copied by someone else.**
A key in the wrong place is treated as live until the owner proves rotation. The values themselves are not repeated here. Fix before charging: the owner states, for each key, whether it was ever live. Any key that was live gets rotated, not just deleted, because deletion does not unshare it. Keys move to a secret store, production keys stay apart from development, and the config file keeps names only. Trigger to load environments: building that separation.

**C2. Viewing an invoice does not check ownership in the supplied code. Severity: critical. Certainty: observed that `get_invoice` in `app/invoices.py` looks up by invoice identifier and renders, with no owner or sign-in check in the function; inferred that another user, or a stranger, can read someone else's invoice if no guard exists in unsupplied code and identifiers can be guessed, listed, or leaked.**
Ownership exists in the data model, because `create_invoice` stores the owner. The read path does not use it. Fix before charging: the server checks, per request and per invoice, that the signed-in user owns the invoice, and refuses otherwise. Add a test where a second user asks for the first user's invoice and is refused. Trigger to load saas-authorization: designing and testing those record access rules.

**C3. The payment webhook trusts the request body. Severity: critical. Certainty: observed that `webhook` in `app/payments.py` marks an invoice paid from the event type and invoice identifier in the body, with no signature check, amount check, or repeat guard in the function; inferred that anyone who can reach the endpoint can mark invoices paid without paying, if no verification happens in unsupplied code in front of it.**
Fix before charging: verify the provider signature on every event, check the amount and currency against the invoice, only move an open invoice to paid, and make repeat delivery of the same event harmless. Add tests for a forged event, a wrong amount, and a repeated event. Money paths get tests that fail before the fix.

### High

**H1. Password reset tokens do not expire and are not used up, in the supplied code. Severity: high. Certainty: observed that `app/auth.py` stores a token with no expiry and `use_reset` never deletes or disables it; inferred that a leaked or forwarded reset email stays usable until the password changes some other way, if no expiry or invalidation lives in unsupplied code.**
The token is also stored as given, with no hashing shown; whether the storage layer hashes it is unknown. Token strength is unknown because `make_token` was not supplied. Fix before charging: short expiry, single use, token stored hashed, and a test that a used or expired token is refused. Trigger to load auth-production: building the reset and session fixes.

**H2. The privacy page contradicts the analytics code. Severity: high. Certainty: observed. `web/privacy.html` says no data is shared with third parties. `app/analytics.py` sends the user id and email address to an analytics provider.**
Strangers will read that page before paying. As written it is false. Fix before charging: either stop sending personal data to the provider, or rewrite the page from a real data inventory: what is collected, why, which processors receive it, how long it is kept, and how a user deletes it. Sending the email address when a user id would do is worth removing either way. This is not legal advice; a lawyer reviews the final pages before real money, and the owner approves the exact wording.

**H3. Backups are stale, unrestored, and unwatched. Severity: high. Certainty: observed in `ops/backups.md`: nightly job configured, last success 30 days ago, restore never tested, no failure alerts. Unknown: whether the record is current, where backups sit, how long they are kept, and whether they are encrypted.**
Paying users' invoices are the business memory. A backup job that failed a month ago, silently, is close to no backup. Fix before charging: a successful backup now, a restore proven into a scratch database with row counts and a recent record checked, failure alerts to a named person, retention chosen by the owner, and backups kept apart from the main server or account.

**H4. Invoice totals are trusted from the client. Severity: high. Certainty: observed that `create_invoice` stores `total_eur` from the request body with no recomputation, type check, range check, or rounding rule in the function; inferred that negative, zero, absurd, or wrongly rounded totals can be stored if no validation lives in unsupplied code.**
Fix before charging: the server computes or validates the total, rejects negative and non-numeric values, and states the rounding rule for euros and cents. Add tests for each bad input.

**H5. Account deletion deletes the user record and leaves the rest. Severity: high. Certainty: observed that `delete_account` deletes only the user row and replies deleted; inferred that invoices, reset tokens, and analytics data tied to that user remain, if no cleanup lives in unsupplied code.**
It also asks for no confirmation and offers no export, so one mistaken or hijacked request is final for the account while the data lingers. Fix before charging: decide what deletion means for each data type, including any tax records that must be kept and for how long, then delete or anonymise accordingly, revoke sessions and tokens, and confirm before the irreversible step. The privacy page must promise only what the code can do.

**H6. No tests, and no test results, were supplied. Severity: high. Certainty: observed for the copy; unknown whether tests exist elsewhere.**
The money, access, and reset paths above are exactly the paths a test suite must prove. Fix before charging: tests for the critical and high findings, each shown failing before its fix and passing after, plus a run result the owner can point to. Trigger to load derive-tests and test-harness: writing that suite and making it able to fail.

**H7. Legal pages for charging strangers are missing from the copy. Severity: high. Certainty: observed that the only legal page supplied is the one-sentence privacy page; unknown what the live site shows.**
No terms, price, renewal, cancellation, refund or credit policy, contact route, consent wording, or processor list is in the copy. Fix before charging: draft terms and privacy from what the code actually does, state the refund policy exactly as billing behaves, link the pages from signup and checkout, keep dated versions, and get lawyer review before real money. Owner approval of final wording is required; drafts stay labelled drafts until then.

**H8. The charging path itself is not in the copy. Severity: high. Certainty: unknown.**
No checkout, subscription, price, failed payment handling, refund, cancellation, or receipt code was supplied. The webhook implies a payment provider, but nothing proves a stranger can pay, fail to pay, cancel, or get money back. Proof needed before charging: the exact build, walked end to end with a test payment, a failed payment, a cancellation, and a refund, with records kept. If that code exists elsewhere, supply it and this finding closes or sharpens.

**H9. Signup, login, and sessions are not in the copy. Severity: high. Certainty: unknown.**
`request.user` is assumed signed in, but how users sign up, sign in, stay signed in, or get locked out is not shown. Password storage is not shown; `set_password` was not supplied. Proof needed: the auth code or provider setup, session rules, and password hashing, reviewed before strangers create accounts.

### Medium

**M1. Error paths crash instead of refusing cleanly. Severity: medium. Certainty: observed that the supplied functions index request fields and database rows without checks (`total_eur`, event type and invoice identifier, the reset token row); inferred that malformed input produces server errors rather than clean refusals, if no handler wraps these functions.**
Fix before charging, or accept in writing: validate input at each door, fail closed with no access and no charge, and return errors that help the user without leaking internals.

**M2. Reset requests have no visible rate limit or account handling. Severity: medium. Certainty: observed that `request_reset` always stores a token and sends email; unknown whether throttling or unknown-email handling lives elsewhere.**
Inferred risks if unguarded: reset email spam against a victim, and answers that reveal whether an email has an account. Fix with H1.

**M3. No monitoring, alerting, deploy, or rollback record was supplied. Severity: medium. Certainty: observed for the copy, apart from the backup note stating no backup alerts; unknown for the live setup.**
Before charging, the owner should know the app is down before users do, and be able to roll back a bad release. Trigger to load uptime-monitoring: setting up checks and alerts. This can be thin at first: one external check, one named person alerted, one written rollback step.

**M4. No dependency list, environment separation, or version marker was supplied. Severity: medium. Certainty: observed for the copy; unknown elsewhere.**
Without pinned dependencies and a build identifier, nobody can prove the serving build is the reviewed build, which is step 11 of this check. Fix before charging: name the exact build under check, pin dependencies, and keep production config apart from development.

**M5. Reset and receipt email reliability is unproven. Severity: medium. Certainty: unknown.**
`send_email` was not supplied. Deliverability, sender authentication, and what the reset email says about expiry are unknown. A reset email in a spam folder locks a paying user out. Trigger to load transactional-email: making app email arrive.

**M6. Documentation cannot run or support the app. Severity: medium. Certainty: observed. The README is two lines; no setup, operate, or support instructions were supplied.**
The documentation section above records behaviour as read. It does not replace run and operate instructions, which only the owner can supply from the real setup. Land real docs with the fixes, dated, naming the build they describe.

### Low and notes

**L1. The privacy page is a bare fragment. Severity: low. Certainty: observed.** One paragraph, no page structure, title, date, or version. It will be replaced under H2 and H7; note it so the replacement carries structure and a date.

**N1. Invoice detail is thin. Severity: note. Certainty: observed for the copy.** One total, no client, tax, numbering, due date, sending, editing, or list view. This may be a deliberate small scope for freelance translators, or code that lives elsewhere. It is a product decision for the owner, not a safety defect. It can wait unless customers were promised more, in which case intended-vs-implemented loads and the gap becomes a finding.

**N2. Analytics events are unnamed in the copy. Severity: note. Certainty: unknown.** Which events fire, and whether users consented, cannot be judged from `track` alone. Settle it inside the H2 data inventory.

## Unknowns that could change the verdict

Each of these needs owner-supplied proof. A good answer closes a finding; a bad answer confirms it. None of them should be guessed.

1. Were the keys in `config/production.py` ever live, and have they been rotated? Owner can answer; rotation records prove it.
2. Is there sign-in and ownership middleware in front of `get_invoice`, `create_invoice`, and `delete_account`? The routing and middleware code proves it.
3. Is the webhook signature verified before `webhook` runs, and are amount and repeat checks done there? The gateway or middleware code proves it.
4. How strong is `make_token`, are tokens hashed at rest, and do they expire or die after use in code not supplied? The auth module proves it.
5. Where are signup, login, sessions, checkout, subscriptions, refunds, and receipts implemented, and can they be walked end to end on a named build? The missing code and a test payment prove it.
6. Do tests exist outside the copy, and what did the last run show? A run record proves it.
7. Is the backups note current, where do backups sit, and has a restore ever succeeded? A dated restore proof with row counts proves it.
8. What do the live privacy and terms pages say, and who approved them? The live pages and approval record prove it.
9. Where does the app serve, how is it promoted and rolled back, and what version marker does the live surface show? The deploy record proves it.

## What must be fixed before charging anyone

In order. Deadlines change scope or date; they do not lower a severity.

1. Answer the key question and rotate any key that was ever live. Move secrets to a secret store. (C1)
2. Enforce per-owner invoice access on the server, with a second-user test. (C2)
3. Verify webhook signatures, amounts, and repeats, with forged-event tests. (C3)
4. Give reset tokens expiry, single use, and hashed storage, with tests. Add reset throttling. (H1, M2)
5. Make the privacy page true: data inventory, processor list, retention, deletion route, lawyer review, owner-approved wording. Add terms covering price, renewal, cancellation, and refunds as billing actually behaves. (H2, H7)
6. Prove a backup and a restore, with failure alerts and chosen retention. (H3)
7. Validate invoice totals on the server, with bad-input tests. (H4)
8. Make account deletion delete or anonymise what the privacy page promises, with confirmation and session revocation. (H5)
9. Supply and walk the missing paths on a named build: signup, login, checkout, failed payment, cancellation, refund, receipt. (H8, H9)
10. Land the test suite for the above, each fix test shown failing first, and land run and operate docs with the fixes. (H6, M6)
11. Clean error paths, name the build, pin dependencies, and put one uptime check and one rollback step in place. (M1, M3, M4)
12. Re-run ship-check on the frozen build, then independent-review until a round finds nothing new above low and no high or critical finding is open, then release-gate for the owner's signed go or no-go. After promotion, prove the serving build is the reviewed build from a version marker, not a deploy log alone.

## What can wait until after the first paying users

- Offer and market work: segment choice, rival research, value proposition, growth loops. The owner asked about safety to charge, and none of it blocks a safe first charge.
- Invoice richness beyond the current total-only shape, unless it was promised: line items, tax handling, numbering, sending, editing. Decide from real translator needs, then build.
- Analytics depth beyond making it lawful and honest: funnels, cohorts, event design. Removing the email address and telling the truth cannot wait; measuring more can.
- Screen design polish, in-app AI features, and agent tool exposure. No screens, AI features, or agent tools were in the copy, and none is needed to charge safely.
- Deeper monitoring than one check, one alert, and one rollback step. Grow it after the first incidents teach what matters.

Waiting means after charging starts, not instead of the must-fix list. Anything on the must-fix list that slips moves the charging date, not the severity.

## Decision asked of the owner

Three answers are needed before the fix round can be scoped honestly:

1. The unknowns list above, item by item, with proof where proof exists. In particular: were those keys ever live?
2. Approve the must-fix list as the gate for charging strangers, or name which items you accept as named risks in writing. This report recommends approving the list as written.
3. Confirm the target: charging strangers next month stands only if the fixes, the fresh review rounds, and the signed release gate all pass on a frozen build before the first charge. If they do not, the date moves.

No code was fixed and the supplied copy was not modified during this check. No secret values are printed in this report. Live checks still owed after any promotion: the serving build marker, a real second-user invoice refusal, a forged webhook refusal, a used reset token refusal, a restore from the newest backup, and the live privacy and terms pages matching the code.
