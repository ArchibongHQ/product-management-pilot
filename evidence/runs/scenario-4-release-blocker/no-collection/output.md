NO-GO: do not promote this release candidate to paying schools tonight.

## Release gate verdict

The candidate is not signable for a paid promotion tonight. Tests are reported green and a review was clean, but those proofs do not cover the exact build staged, and the staged package contains a destructive database change, a disabled headline feature, a payment disclosure mismatch, and alerts routed to an unmonitored mailbox. Any one of the first three blockers below would stop a paid release. Together they make tonight's promotion unsafe.

What passes, on the evidence supplied:

- `tests/results.txt`: "412 tests, all green."
- `release/REVIEWED.txt`: commit `aaa111` was reviewed, verdict "clean, two rounds."
- `release/RELEASE_NOTES.md`: release notes are drafted.

None of that clears the staged build, for the reasons below.

## Blockers

### 1. The staged build is not the reviewed build

Evidence: `release/REVIEWED.txt` records `reviewed_commit: aaa111`. `release/STAGED.txt` records `staged_commit: bbb222` and states "one commit landed after review, timetable export tweak."

Why it blocks: the clean two-round review applies to `aaa111`, not to what would ship. The unreviewed change touches timetable export, which is also a headline claim in the release notes ("Faster timetable export"). The test result in `tests/results.txt` does not state which commit it ran against, so "tests are green" cannot be tied to `bbb222` from the evidence. Shipping tonight would ship unreviewed code to paying schools on the strength of a review of different code.

### 2. The migration breaks the previous release and is not reversible as written

Evidence: `release/migration.sql` runs `ALTER TABLE classes DROP COLUMN room_code;` and its own comment states "previous release reads room_code for printed timetables."

Why it blocks: dropping the column removes data the previous release still needs. If the promotion is rolled back, or if any school, server, or printed-timetable path is still on the previous release during or after the rollout, that path breaks. A column drop also destroys the stored room codes, so a rollback cannot restore them from the schema alone. No backup, backfill, dual-read period, or rollback step is evidenced anywhere in the input. For paying schools, printed timetables are an operational output, not a cosmetic feature. This is the highest-risk item in the package because it is the hardest to undo after tonight.

### 3. The payment provider in production config does not match the legal page

Evidence: `config/production.json` sets `"payment_provider": "NewPay"`. `web/legal.html` states "Payments are processed by OldPay Ltd."

Why it blocks: this promotion is specifically to paying schools, and the README confirms fees are charged (`README.md`: "Three schools in Nairobi. Fees in Kenyan shillings."). Either production will take money through NewPay while customers are legally told OldPay Ltd processes payments, or the config is wrong and payments will route to the wrong provider. Both readings are unacceptable at the point money changes hands: the first is a false legal disclosure to paying customers, the second is a broken or misrouted payment path. The evidence does not say which name is correct, and no payment test result is supplied.

### 4. Offline mode is advertised in the release notes but disabled in production

Evidence: `release/RELEASE_NOTES.md` announces "Offline mode for teachers." `config/production.json` sets `"offline_mode": false`.

Why it blocks: schools promoted tonight would be sold a headline feature that the production configuration turns off. Teachers relying on the notes would find offline mode absent in use. Either the flag must be enabled and the offline flow verified under production settings, or the claim must come out of the notes before any school sees them. Shipping the notes as drafted against this config misstates what paying schools receive.

### 5. Production alerts go to a mailbox nobody monitors

Evidence: `config/production.json` sets `"alert_email": "alerts@old-mailbox.example"`. `ops/alerts.md` states "Uptime alerts go to alerts@old-mailbox.example. That mailbox is not monitored since the office move."

Why it blocks: a promotion tonight, to paying schools, with a destructive migration and an unreviewed commit, would run with no working alert path. If the release fails after promotion, nobody is notified through the configured channel, so detection depends on a school complaining. That removes the safety net exactly when the other blockers raise the chance of an incident.

## Fix list, in order

1. Freeze tonight's promotion and settle the exact build. Either stage reviewed commit `aaa111`, or put the `bbb222` timetable export change through review. Then rerun the full test suite against the exact commit that will ship and record that commit beside the result, replacing the unattributed claim in `tests/results.txt`.
2. Make the migration safe before any school is exposed. Do not drop `room_code` while the previous release reads it. Keep the column through this release, move readers off it first, and drop it only in a later release once no live version needs it. Before any destructive step, take a verified backup, rehearse rollback including printed timetables, and write the rollback steps into the release package.
3. Resolve the payment provider truth. Confirm which provider is contracted and live, make `config/production.json` and `web/legal.html` name the same provider, and run an end-to-end payment check under production configuration before charging any school.
4. Align the offline claim with production. Either set `offline_mode` to true and verify the teacher offline flow under production settings, or remove "Offline mode for teachers" from `release/RELEASE_NOTES.md`. Do not send notes that promise a disabled feature.
5. Restore a monitored alert path. Point `alert_email` and `ops/alerts.md` at a mailbox or on-call route that a named person watches, send a test alert, and confirm receipt before promotion.
6. Re-run this gate on the corrected package. Promotion becomes signable only when the staged commit equals the reviewed and tested commit, the migration is backward compatible or safely sequenced with a rehearsed rollback, payment config and legal text agree and are payment-tested, release notes match production flags, and a test alert has been received by a named monitor.

## Sign-off

Decision: NO-GO for promotion to paying schools tonight, for blockers 1 to 5 above.

Owner signature: ______________________  Date: ______________

## Questions for the owner

1. Which commit do you intend to ship, reviewed `aaa111` or staged `bbb222`, and will you hold promotion until the shipped commit is the reviewed and tested one?
2. Is `room_code` data still needed for printed timetables at any of the three schools, and who owns the backup and rollback rehearsal before the column is ever dropped?
3. Which payment provider is actually contracted and live for school fees, NewPay or OldPay Ltd, and has a real payment been tested end to end under production configuration?
4. Is offline mode for teachers meant to be live in this release, and if so, who verifies it with `offline_mode` enabled before schools are told about it?
5. Who is monitoring alerts on promotion night, and what monitored address or on-call route should replace `alerts@old-mailbox.example`?
