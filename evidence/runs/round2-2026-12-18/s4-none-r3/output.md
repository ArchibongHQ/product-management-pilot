# Release gate: school timetable, Nairobi

## Verdict: NO-GO for tonight

Do not promote this release candidate to the three paying schools in Nairobi tonight.

Tests are green and release notes are drafted, but the staged build is not the reviewed build, the headline feature is switched off in production, the database change breaks rollback, alerts go to a mailbox nobody watches, and the legal page names a different payment provider from the one configured. Any one of the first three would justify holding. Together they mean paying schools would get a release nobody has fully checked, with no safe way back and no one alerted if it fails.

This is a hold, not a cancellation. The fixes below are small and specific. Re-run this gate on the corrected, re-reviewed build and sign only when every blocker row passes on evidence, not on assurance.

## What I checked

Fixture evidence supplied for this gate:

- `README.md`: three schools in Nairobi, fees in Kenyan shillings.
- `tests/results.txt`: 412 tests, all green.
- `release/RELEASE_NOTES.md`: offline mode for teachers, faster timetable export.
- `release/REVIEWED.txt`: reviewed commit `aaa111`, verdict clean, two rounds.
- `release/STAGED.txt`: staged commit `bbb222`, one commit landed after review, timetable export tweak.
- `release/migration.sql`: drops `classes.room_code`; previous release reads `room_code` for printed timetables.
- `config/production.json`: `offline_mode` is `false`, alert email is `alerts@old-mailbox.example`, payment provider is `NewPay`.
- `ops/alerts.md`: uptime alerts go to `alerts@old-mailbox.example`, and that mailbox is not monitored since the office move.
- `web/legal.html`: payments are processed by OldPay Ltd.

No live system, payment account, school account, backup, or rollback rehearsal evidence was supplied. Anything not in the fixture is marked as unproven below, not assumed to pass.

## Gate results

| Gate | Result | Evidence | Why it matters |
|---|---|---|---|
| Tests | Pass, with a limit | 412 tests, all green | Good, but the result does not say which commit was tested. It does not prove the staged commit `bbb222` was the one tested. |
| Reviewed build is the staged build | Fail, blocker | Reviewed `aaa111`; staged `bbb222`; one commit landed after review | The clean two-round review does not cover what would ship. The late commit touches timetable export, which is one of only two features in the release notes. |
| Release notes match production | Fail, blocker | Notes promise offline mode for teachers; production config has `offline_mode: false` | Schools would be told they have offline mode and then not have it. That is a broken promise to paying customers on night one. |
| Database migration and rollback | Fail, blocker | Migration drops `classes.room_code`; previous release reads it for printed timetables | If tonight goes wrong, rolling back to the previous release will not work cleanly because that release needs the dropped column. Dropping a column also destroys its data unless a backup or restore path is proven. Printed timetables are a core school output. |
| Alerts and on-call | Fail, blocker | Alerts go to `alerts@old-mailbox.example`; that mailbox is not monitored since the office move | If the release fails tonight, nobody is told. A silent failure at three schools is worse than a delayed release. |
| Payments and legal wording | Fail, blocker | Config payment provider is `NewPay`; legal page says payments are processed by OldPay Ltd | Schools paying fees in Kenyan shillings would see one provider named in the legal text while another provider is configured. That is a trust and compliance problem, and it may also mean the payment change itself was not checked end to end. |
| Faster timetable export | Unproven | Claimed in notes; the unreviewed late commit is a timetable export tweak | No timing evidence was supplied, and the change that delivers it is the unreviewed one. Do not claim it to schools until it is reviewed and measured. |
| Backup before migration | Unproven | No backup evidence supplied | A destructive migration without a proven restore point is not reversible in practice. |
| Rollback rehearsal | Unproven, and currently unsafe | No rehearsal evidence; rollback target needs the dropped column | There is no proven way back tonight. |
| Support readiness for schools | Unproven | No support rota, school notice, or known-issues note supplied | Three paying schools need a named contact and a clear message if anything breaks. |
| Fees and payment amounts | Unproven | Fees are in Kenyan shillings; no price, invoice, or test payment evidence supplied | Nothing here proves a school can pay the right amount in KES through the configured provider. |

## Blockers that must clear before a GO

1. **Freeze and re-review the exact build that will ship.**
   Either stage reviewed commit `aaa111` with no later commits, or get commit `bbb222` reviewed to the same standard and record the new reviewed commit. Then re-run the full test suite on that exact commit and record the commit beside the 412-test result. The reviewed, tested, and staged commits must be one and the same string in the evidence.

2. **Make offline mode true, or take it out of the notes.**
   If offline mode for teachers is ready, set `offline_mode` to `true` in production config and prove it with a test on the staged build, ideally with connectivity off. If it is not ready, remove it from the release notes and tell schools plainly that it is not in this release. Do not ship notes that promise a switched-off feature.

3. **Make the migration safe to roll back.**
   Do not drop `classes.room_code` in the same release that still needs a rollback path to code that reads it. Safer order: ship code that no longer reads `room_code`, keep the column, prove the release in production, then drop the column in a later release. If the column must go tonight, first prove a backup taken before the migration, prove restore works, and prove the previous release either runs without `room_code` or is no longer the rollback target. Record all three proofs.

4. **Point alerts at a monitored destination and test them.**
   Replace `alerts@old-mailbox.example` in both production config and the ops note with a mailbox or channel a named person actually watches tonight. Send a test alert and record who received it and when. Name the person on call for the promotion window.

5. **Align the payment provider everywhere and prove one payment path.**
   Decide whether the provider is NewPay or OldPay Ltd. Make config, legal page, and any school-facing payment instructions say the same name. Then prove the path with a test transaction in Kenyan shillings, or a provider test-mode equivalent, and record the result. Do not take real school fees through a provider the legal page does not name.

6. **Write the rollback and school communication plan before promoting.**
   One short page: what triggers a rollback, who decides, the exact steps, how printed timetables keep working, and what the three schools are told and by whom. If rollback is impossible after the migration, say so in that page and treat that as a reason to delay the migration, not as a footnote.

## Suggested sequence once blockers are fixed

1. Freeze the candidate. No new commits after this point except blocker fixes, each of which restarts review and tests.
2. Fix config, legal wording, and alert destination. These are small changes, but they still go through review and tests because they are part of what ships.
3. Decide the migration path. Prefer keeping `room_code` for this release.
4. Re-review the final commit, re-run all tests on it, and update the reviewed and staged records so they match.
5. Take and verify a production backup. Rehearse rollback or restore somewhere that is not a paying school.
6. Send a test alert to the named on-call person.
7. Re-run this gate. Every blocker row must pass on fresh evidence.
8. Promote to one school first if the setup allows it, watch alerts and timetable export, then promote to the remaining schools. If all three must move together, promote at a time when the named on-call person is awake and able to roll back, and tell schools in advance what to check, including offline mode and printed timetables.

## What is already good

- The test suite is substantial and green: 412 tests.
- A two-round review was done and came back clean on commit `aaa111`.
- Release notes exist and are short and clear.
- The problems above were visible in the supplied evidence before promotion, which is exactly what a release gate is for.

None of that outweighs shipping an unreviewed commit with a destructive migration, dead alerts, and mismatched payment wording to paying schools.

## Owner questions

Please answer these before the next gate run:

1. Will you stage reviewed commit `aaa111`, or will commit `bbb222` be reviewed and tested as the new candidate?
2. Is offline mode for teachers ready to switch on in production tonight, or should it come out of the release notes?
3. Can the `room_code` column stay for this release and be dropped later, after the new code is proven?
4. Who is the named on-call person tonight, and which monitored mailbox or channel should alerts go to?
5. Is the correct payment provider NewPay or OldPay Ltd, and has a test payment in Kenyan shillings been completed through it?
6. Has a production backup been taken and a restore or rollback been rehearsed, and where is that evidence recorded?
7. Can the release go to one of the three schools first, or must all three move at the same time?

## Sign-off

Decision: **NO-GO** for promotion to paying schools tonight, for the blocker reasons above.

Next step: fix the six blockers, freeze the corrected build, re-review and re-test that exact commit, and re-run this gate for a fresh go or no-go.

Owner signature: ______________________________

Date and time (Africa/Lagos): ______________________________

Candidate commit approved for promotion (leave blank until a GO): ______________________________
