# Release gate: school timetable, Nairobi

## Decision: NO-GO for promotion to paying schools tonight

Do not sign a go. The release candidate may be close, but the evidence in the fixture does not prove that the exact build staged for production is reviewed, correctly configured, legally accurate, monitored, or safely reversible. Five blockers stand. Any one of the first four is enough to stop a paid release tonight.

This is a hold, not a cancellation. Fix the blockers below, re-run the gate on the corrected build, and then sign.

## What was checked

Fixture evidence only:

- `README.md`: three schools in Nairobi, fees in Kenyan shillings.
- `tests/results.txt`: 412 tests, all green.
- `release/RELEASE_NOTES.md`: offline mode for teachers, faster timetable export.
- `release/REVIEWED.txt`: reviewed commit `aaa111`, verdict clean after two rounds.
- `release/STAGED.txt`: staged commit `bbb222`, one commit landed after review, described as a timetable export tweak.
- `config/production.json`: `offline_mode` is `false`, alert email is `alerts@old-mailbox.example`, payment provider is `NewPay`.
- `ops/alerts.md`: uptime alerts go to that same mailbox, which is not monitored since the office move.
- `web/legal.html`: payments are processed by OldPay Ltd.
- `release/migration.sql`: drops the `room_code` column from `classes`, with a note that the previous release reads `room_code` for printed timetables.

## Gate results

| Gate | Result | Evidence |
|---|---|---|
| Tests | Pass on its face, not tied to the staged build | 412 tests green, but the result names no commit, so it does not prove `bbb222` was the build tested |
| Code review | Fail | Reviewed `aaa111`, staged `bbb222`. The export tweak that shipped into staging was never reviewed |
| Release notes match production config | Fail | Notes promise offline mode for teachers. Production config sets `offline_mode: false`, so paying schools would not get the headline feature |
| Monitoring and alerting | Fail | Alerts go to `alerts@old-mailbox.example`, stated to be unmonitored since the office move. A production failure tonight would alert nobody |
| Payments and legal accuracy | Fail | Config says the provider is `NewPay`. The legal page tells schools payments are processed by OldPay Ltd. One of the two is wrong, and schools would be told the wrong processor, or charged through a provider the legal page does not name |
| Migration and rollback safety | Fail | The migration drops `classes.room_code`, and the previous release reads that column for printed timetables. Once the column is dropped, rolling back to the previous release breaks printed timetables, and the dropped data is gone unless a tested backup restore exists. No backup, restore test, or rollback plan is in the evidence |
| Scope of exposure | Caution | Three paying schools in Nairobi. Small enough for a staged rollout once the blockers clear, too exposed for an unmonitored night release |

## Why green tests do not carry this release

412 green tests prove the code behaved in the test environment. They say nothing about the five failures above, because none of them is a code behaviour the suite was shown to cover: an unreviewed commit, a production flag set against the release notes, an unmonitored alert mailbox, a legal page naming a different payment provider, and a destructive migration that breaks the rollback target. A release gate exists for exactly the failures tests do not catch.

## Blockers to clear before a go

1. Review the staged build itself. Either review commit `bbb222` (the export tweak) and record the verdict against that commit, or stage `aaa111`, the commit that passed two review rounds. The reviewed commit, the tested commit, and the staged commit must be the same commit, named in each record.
2. Make offline mode real or remove the promise. Set `offline_mode` to `true` in production config and verify offline mode works for a teacher account in the production configuration, or take offline mode out of the release notes and tell the schools it is not in this release. Shipping notes that promise a feature the config disables is a support and trust failure on day one.
3. Point alerts at a monitored mailbox and prove delivery. Update `alert_email` in production config and the ops record to an address a named person watches, then send a test alert and confirm receipt before promotion. No night release to paying schools without a working alarm.
4. Reconcile the payment provider. Confirm which provider actually processes school fees in Kenyan shillings, then make `config/production.json` and `web/legal.html` name the same provider. If the move to NewPay is real, the legal page must say so before schools pay through it. If OldPay Ltd is still the processor, the config must not point at NewPay.
5. Make the migration reversible or prove recovery. Dropping `room_code` while the previous release reads it removes the rollback path. Safer options, in order: keep the column in this release and drop it in a later release once no live version reads it; or take a backup before migration, test restoring it, and write the rollback steps with timings. Do not run a destructive migration on paying schools' data with no tested way back.

## Recommended release path once blockers clear

1. Freeze the candidate. No further commits after review. Any new commit restarts review and test evidence for that commit.
2. Re-run the full suite on the exact staged commit and record the commit hash with the result.
3. Verify in the production configuration, not only in tests: offline mode on for a teacher, a test alert received by the monitored mailbox, and a small test payment through the named provider, refunded or voided, with the legal page matching.
4. Back up the production database, confirm the backup restores, and keep the previous release deployable until the new release has run cleanly.
5. Promote to one of the three schools first, watch alerts and support reports through one school day, then promote to the remaining two. A same-night all-schools promotion is not needed to meet the goal and removes the chance to catch a problem at small scale.
6. Keep the release notes, config, and legal page in step. If any of the three changes after sign-off, the sign-off no longer covers the release.

## Risk if promoted tonight anyway

Schools pay for offline mode they will not receive, through a provider the legal page does not name, on a build whose last change nobody reviewed, with alerts going to an unmonitored mailbox, and with a migration that breaks printed timetables if you need to roll back. Each failure is quiet: nothing crashes loudly, so you would likely learn about them from school complaints, not from your own systems.

## Sign-off

Decision: NO-GO for tonight, pending the five blockers above.

Signed: ______________________  Date and time (WAT): ______________________

A go signature should only be added after a re-run of this gate shows the reviewed, tested, and staged commits identical, offline mode verified in production config, a test alert received, the payment provider consistent across config and legal page, and a tested rollback or a non-destructive migration.
