# Release gate: school timetable, Nairobi

## Decision: NO-GO for promotion to paying schools tonight

Do not promote the staged build. Tests being green is not enough, because the build that would ship is not the build that was reviewed, one advertised feature is switched off in production, the migration breaks rollback, the legal page names the wrong payment company, and failure alerts go to a mailbox nobody reads. Each item below blocks on its own. Together they mean paying schools in Nairobi, paying in Kenyan shillings, would be charged for a release we cannot yet prove, watch, or safely undo.

## Evidence checked

| Gate item | What the records show | Verdict |
|---|---|---|
| Reviewed build is the staged build | Review cleared commit `aaa111`, clean over two rounds. The staged build is `bbb222`, one commit later, a timetable export tweak. That commit has no review round. | Fail |
| Test gate on the exact staged build | The test record says 412 tests, all green. It does not name the commit, the suites that ran, any suite that did not run, or an exit code. It is a report handed over, not gate evidence for `bbb222`. | Not proven |
| Release notes match what runs | The notes promise offline mode for teachers. Production config has `offline_mode: false`. The notes also promise faster timetable export, which is the unreviewed change in `bbb222`. | Fail |
| Migration and rollback | `migration.sql` drops the `room_code` column. The same file notes the previous release reads `room_code` for printed timetables. After this migration, rolling back to the previous release breaks printed timetables, and the dropped data is gone. | Fail |
| Payment and legal claims agree | Production config names the payment provider as NewPay. The public legal page says payments are processed by OldPay Ltd. Schools would be told one company takes their money while another is configured to do it. | Fail |
| Alerts reach a person | Uptime alerts go to `alerts@old-mailbox.example`, and the ops note says that mailbox has not been monitored since the office move. A failure tonight would alert nobody. | Fail |
| Owner preview | Nothing in the records shows you have tried the staged build, or which flows were checked. | Not proven |

## What must happen before a go

1. Review `bbb222` in a fresh independent round covering everything it adds, and fix anything above Low. Or stage `aaa111`, the build already cleared, and hold the export tweak for the next release.
2. Run the full applicable test gate on the exact commit to be promoted. Record the exit code, the suites that ran, and any suite that did not run with the reason.
3. Make the release notes true. Either switch offline mode on in production and prove it works for a teacher with no connection, or remove the claim from the notes. The same applies to the faster export claim once `bbb222` is reviewed and timed.
4. Replace the destructive migration with a safe sequence. Keep `room_code` in this release, stop reading it first, and drop it in a later release after the rollback window has passed. If the column truly must go tonight, prove a backup and restore first, and write a rollback plan that does not need the column. Apply the migration before promotion and re-read the migration ledger to prove it landed.
5. Correct the legal page to name the provider that will actually process school payments, and prove one end to end payment in Kenyan shillings on the production setup before charging schools.
6. Point uptime alerts at a monitored mailbox and send a test alert that a named person confirms receiving.
7. Give you a preview of the exact staged build with a short list of flows to try, including offline mode and timetable export, before you sign a go.
8. After promotion, prove the new build is the one serving, by checking something the release adds and something it removes in the live response, then run the smoke checks and tag the release.

None of these needs a waiver decision from you tonight. They are fixes and proof, and the release can be re-gated as soon as they are done. Waiving any of them to hit tonight would mean selling an unreviewed build, advertising a switched-off feature, and losing the ability to roll back cleanly.

## Sign-off

Decision: **NO-GO** for promotion to paying schools tonight.

Owner signature: ______________________  Date: ______________

## One question for you

1. Which monitored mailbox should uptime alerts go to, now that the old mailbox is unread?
