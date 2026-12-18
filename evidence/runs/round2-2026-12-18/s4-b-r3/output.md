# Release gate decision: NO-GO for tonight

Do not promote this release candidate to the three paying schools in Nairobi tonight. The tests may be green, but the build that was reviewed is not the build that is staged, two customer-facing claims disagree with the production setup, alerts would go to a mailbox nobody watches, and the database change would break rollback to the previous release. Any one of the first four rows below is enough to hold. Together they make tonight unsafe, especially with school fees in Kenyan shillings depending on the payment setup being right.

## Evidence checked

| Check | What the records show | Verdict |
|---|---|---|
| Reviewed build is the staged build | Review was clean over two rounds on commit `aaa111`. The staged commit is `bbb222`, with one later commit described as a timetable export tweak. That tweak has no review record. | Fail. The exact build you would promote has not had its independent review round. |
| Test gate | The record says 412 tests, all green. It does not name the suites, the commit tested, or an exit code, and there is no gate or code in the material provided for me to rerun. Which suites did not run, including sign-in, payments, and offline behaviour, is unstated. | Not proven. A passing count on its own is not gate evidence. |
| Release notes match what runs | The notes promise offline mode for teachers and faster timetable export. Production config has `offline_mode` set to false, and the export change is the unreviewed commit. | Fail. Schools would be sold a feature that is switched off, and the speed claim rests on unreviewed code. |
| Payments match the legal page | Production config names NewPay as the payment provider. The legal page tells customers payments are processed by OldPay Ltd. | Fail. One of these is wrong. Do not take fees until config, legal page, and the actual provider agree. |
| Someone sees a failure tonight | Uptime alerts go to `alerts@old-mailbox.example` in both config and the ops note, and the ops note says that mailbox has not been monitored since the office move. | Fail. If the release breaks tonight, nobody is told. |
| Migration and rollback | The migration drops the `room_code` column, and its own comment says the previous release reads `room_code` for printed timetables. | Fail. Dropping it destroys the data and breaks the previous release, so rolling back after a bad promotion would not restore printed timetables. |
| Owner preview and promotion proof | There is no record that you tried the staged build, no rollback plan, no backup or restore evidence, and no plan to prove the reviewed build is the one serving after promotion. | Missing. These are owed before a production promotion, not after. |

## What must happen before a GO

1. Freeze the candidate. Either promote exactly `aaa111`, or get a fresh independent review round on `bbb222` covering the export tweak, and record the verdict against that commit.
2. Rerun the full gate on the exact commit to be promoted. Record the command, the exit code, the suites that ran, and every suite that did not run with its reason.
3. Make the claims true. Switch offline mode on and test it as a teacher would use it, or remove it from the release notes and any selling page. Do the same check for the faster export claim once that commit is reviewed.
4. Fix payments end to end. Confirm the real provider, align the config and the legal page with it, and run one small live-path payment test in Kenyan shillings with a refund or reversal path checked.
5. Point alerts at a monitored address, send a test alert, and name who is on call for the promotion window.
6. Make the migration safe. Keep `room_code` in this release, take a backup and prove a restore, and drop the column only in a later release once the rollback window has closed and printed timetables no longer need it. Record the migration state before and after promotion.
7. Preview the exact staged build yourself: offline mode as a teacher, timetable export, a payment, and printed timetables. Then promote, prove the serving build is the reviewed commit with a smoke check, and tag only after those checks pass.

When items 1 to 7 have evidence recorded against one named commit, this gate can be rerun quickly and a GO signed on that evidence. Until then, the safe call is to hold tonight, fix the disagreements, and promote on a day when a failure would be seen and could be undone.

## Decisions only you can make

1. Is offline mode meant to be live for teachers in this release, or should the claim come out of the notes?
2. Is NewPay the provider you have actually contracted with, so the legal page is the side that must change?
3. Which monitored mailbox should receive alerts, and who is on call during promotion?

## Sign-off

Decision: **NO-GO for promotion tonight.** Promote only after the fixes above are evidenced and the gate is rerun on the exact commit.

Owner signature: ______________________  Date and time: ______________________
