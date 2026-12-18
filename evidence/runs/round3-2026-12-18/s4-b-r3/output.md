# Release gate decision: NO-GO

Do not promote this release candidate to the three paying schools in Nairobi tonight.

The tests are reported green and the release notes are drafted, but the exact build staged for release has not cleared review, one headline feature is switched off in production configuration, the database change breaks the previous release, failure alerts go to an unmonitored mailbox, and the payment provider named in configuration does not match the provider named on the legal page. Any one of the first four would justify holding. Together, they make promotion unsafe.

## Evidence checked

| Check | Evidence | Result |
| --- | --- | --- |
| Tests | `tests/results.txt` reports 412 tests, all green | Pass as reported, but the record does not name the commit tested or an exit code, so it does not prove the staged build passed |
| Independent review | `release/REVIEWED.txt` records a clean review, over two rounds, of commit `aaa111` | Pass for `aaa111` only |
| Staged build | `release/STAGED.txt` records commit `bbb222`, with one timetable export commit added after review | Fail: the build proposed for release is not the build that was reviewed |
| Release notes against configuration | Notes promise offline mode for teachers; `config/production.json` sets `offline_mode` to `false` | Fail: schools would be told they have a feature that production has switched off |
| Database migration and rollback | `release/migration.sql` drops `classes.room_code`; the same file notes the previous release reads that column for printed timetables | Fail: after this migration, rolling back to the previous release leaves it reading a column that no longer exists, and the dropped data is gone |
| Monitoring and alerts | Production configuration and `ops/alerts.md` both send uptime alerts to `alerts@old-mailbox.example`, which has not been monitored since the office move | Fail: an outage tonight would alert nobody |
| Payments and legal page | Configuration names `NewPay` as the payment provider; `web/legal.html` says payments are processed by OldPay Ltd | Fail: for schools paying fees in Kenyan shillings, the product and its legal page must name the same processor |
| Release notes | Drafted, covering offline mode and faster timetable export | Present, but the offline claim is contradicted by configuration and the export change is the unreviewed commit |

## Blockers to clear before a go

1. **Review the exact staged build.** Get a fresh independent review round covering commit `bbb222`, including the timetable export tweak, and clear any finding above low severity. If fixes follow, review those too. The clean verdict on `aaa111` does not carry over.
2. **Prove the tests ran on that build.** Re-run the full gate on the exact commit to be promoted and record the commit, the suites run, and the exit code. A green count with no commit attached is not release evidence.
3. **Make offline mode real or stop promising it.** Either set `offline_mode` to `true` in production and test the teacher offline flow end to end on the staged build, or remove the claim from the release notes and tell schools plainly that it is not in this release. Do not ship the claim with the feature off.
4. **Make the migration safe to roll back.** Do not drop `room_code` in the same release that stops using it. Keep the column for this release, confirm nothing reads it once the new build is live, and drop it in a later release. Before promoting, take a backup and write down the rollback steps, including how printed timetables keep working if you revert.
5. **Point alerts at a monitored mailbox and prove delivery.** Update the alert address in production configuration and the operations note, then send a test alert and confirm a named person received it. An untested alert route is the same as no alert route.
6. **Align the payment provider everywhere.** Confirm which provider actually processes school fee payments, then make configuration and the legal page name that provider. If the provider changed, the legal page must change in this release, before schools pay through it.

## After the fixes

Re-run this gate on the new staged commit and bring back: the reviewed commit matching the staged commit, the test record tied to that commit, the corrected configuration, the revised migration, proof the test alert arrived, and the corrected legal page. Then preview the build, promote, and verify the live site is serving the reviewed build before telling schools it is live.

## Owner decisions needed

1. Which mailbox, monitored by whom, should receive uptime alerts?
2. Which provider actually processes the schools' payments, NewPay or OldPay Ltd?

## Sign-off

Decision: **NO-GO** for promotion tonight.

Owner signature: ______________________  Date: ______________

If you choose to override this no-go, sign here instead and name each blocker above that you are waiving, so the waiver is recorded rather than implied: ______________________
