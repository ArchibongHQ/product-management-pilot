# Release gate: school timetable

## Verdict: NO-GO for promotion to paying schools tonight

Do not sign a go. The tests are green, but the release package contradicts itself in five places that matter to paying schools in Nairobi. Any one of the first four below is enough to hold the release. Together they mean the staged build is not the reviewed build, a headline feature is switched off, failures would alert nobody, the payment and legal records name different providers, and rollback after the migration would break printed timetables in the previous release.

This is a hold, not a cancellation. Each blocker has a small, named fix and a check that proves it. Promote only after every blocker is closed on the exact commit being promoted, and sign the new gate record for that commit.

## Evidence checked

- `README.md`: three schools in Nairobi, fees in Kenyan shillings.
- `tests/results.txt`: 412 tests, all green.
- `release/RELEASE_NOTES.md`: offline mode for teachers, faster timetable export.
- `release/REVIEWED.txt`: reviewed commit `aaa111`, clean after two rounds.
- `release/STAGED.txt`: staged commit `bbb222`, one commit after review, a timetable export tweak.
- `config/production.json`: `offline_mode` is `false`, alert email is `alerts@old-mailbox.example`, payment provider is `NewPay`.
- `ops/alerts.md`: uptime alerts go to `alerts@old-mailbox.example`, and that mailbox is not monitored since the office move.
- `web/legal.html`: payments are processed by OldPay Ltd.
- `release/migration.sql`: drops `classes.room_code`, with a note that the previous release reads `room_code` for printed timetables.

No evidence was provided for a backup taken before migration, a rollback rehearsal, a live payment test, a monitored on-call rota for tonight, or support cover for the three schools after promotion. Those gaps are treated as unproven, not as passes.

## Gate results

| Gate | Result | Evidence and risk | Fix required before go |
| --- | --- | --- | --- |
| Tests | Pass, with a limit | 412 tests are green. That proves the tested code paths pass. It does not prove the production config, legal page, alert route, or staged commit match the release notes, because the mismatches below survived a green run. | Keep the green run, and add or run checks that compare release notes to production flags, legal provider to configured provider, and alert address to the monitored address. Re-run the full suite on the final staged commit. |
| Reviewed code is the shipped code | Fail, blocker | Reviewed commit is `aaa111`. Staged commit is `bbb222`. The extra commit is described as a timetable export tweak, which touches one of the two features in the release notes. The clean two-round verdict does not cover the build you would promote. | Review the diff from `aaa111` to `bbb222`, or restage `aaa111`. Record the reviewed commit and staged commit as the same value in the gate record. No exceptions for a small tweak. |
| Headline feature works as announced | Fail, blocker | Release notes promise offline mode for teachers. Production config sets `offline_mode` to `false`. Schools would be told they have a feature that is switched off. | Decide one truth. Either set `offline_mode` to `true` and prove offline mode end to end on the staged build, including a teacher device going offline and reconnecting, or remove offline mode from the release notes and tell schools plainly that it is not in this release. |
| Someone will know if it breaks | Fail, blocker | Production alerts go to `alerts@old-mailbox.example`. The ops note says that mailbox is not monitored since the office move. A failure tonight could run unseen while schools are paying for the service. | Point `alert_email` and the uptime alert route at a monitored address or rota. Send a test alert, confirm a named person receives and acknowledges it, and record who is on call for the first night and the first school day after promotion. |
| Payments and legal terms agree | Fail, blocker | Production config names `NewPay` as the payment provider. The legal page tells customers payments are processed by OldPay Ltd. For paying schools, that mismatch creates contract, receipt, refund, and dispute risk, and it undermines trust at the exact moment fees in Kenyan shillings are taken. | Confirm which provider is contracted and live. Make config, legal page, receipts, and support scripts name the same provider. Run one controlled live or provider test payment in Kenyan shillings through the production path, confirm the receipt wording, and confirm how a refund or failed payment is handled before schools are charged. |
| Migration and rollback are safe | Fail, blocker | The migration drops `classes.room_code`. The migration note says the previous release reads `room_code` for printed timetables. If promotion goes wrong and you roll back the code, the old code will look for a column that no longer exists, and printed timetables can break. Dropping the column also destroys its data unless a backup or copy is kept. | Do not drop the column in this release. Ship an expand-and-contract change: keep `room_code`, stop writing or reading it in the new release only if that is proven safe, and drop it in a later release after the rollback window has closed. Before any migration, take a backup, prove it restores, rehearse rollback to the previous release against the migrated database, and print a timetable from the rolled-back build. |
| Release notes are accurate | Fail | The notes announce offline mode that config disables, and say nothing that would warn schools about a payment provider change. Notes drafted is not the same as notes true. | Rewrite the notes after the fixes above. State only what the staged build actually does, name any provider change schools will see on receipts, and state any action schools or teachers must take. |
| Support readiness for tonight | Not proven | No on-call name, monitored alert route, school communication, or rollback trigger is in the evidence. Promoting at night to paying schools without those items leaves the first failure to be found by a school. | Name the on-call person, the rollback decision maker, the trigger for rollback, and the message to the three schools if promotion is delayed or reversed. Keep the first promotion window staffed until schools have used the release on a normal school day. |

## Why green tests do not override this

The 412 green tests are a real pass and should stay in the record. They do not cover the failures above because those failures live between files, not inside one function: notes against config, config against legal page, reviewed commit against staged commit, migration against the previous release, and alert config against the ops note. A release gate exists to catch exactly that class of problem before paying customers do.

## Shortest safe path to go

1. Freeze the candidate. No new commits except blocker fixes, and every fix restarts review for the changed diff.
2. Fix the migration first: remove the column drop from this release, take and restore-test a backup, and rehearse rollback with a printed timetable check.
3. Resolve the payment provider truth, align config and legal page, and prove one Kenyan shilling payment path with correct receipt wording.
4. Resolve offline mode: switch it on and prove it, or remove it from the notes.
5. Move alerts to a monitored route, send and acknowledge a test alert, and name tonight's on-call person.
6. Review the exact final commit, restage that commit, re-run the full 412-test suite plus the new cross-file checks, and confirm reviewed and staged commits match.
7. Rewrite the release notes to match the final build, then rerun this gate and sign the new record.

If those steps cannot be finished and proven tonight, keep the current release running for the three schools and promote on the next staffed window. A one-night delay costs little. A broken printed timetable, a silent outage, or a payment taken under the wrong provider name costs trust with paying schools.

## Questions for the owner

1. Who is the named on-call person for tonight and the first school day after promotion, and which monitored address or phone should alerts use?
2. Is NewPay or OldPay Ltd the contracted live payment provider for school fees in Kenyan shillings?
3. Is offline mode meant to ship in this release, or should it be removed from the release notes until it is switched on and proven?

The no-go verdict does not depend on the answers. The answers decide which fix is applied for each blocker.

## Sign-off

Decision: **NO-GO** for promotion to paying schools tonight.

Reason in one line: the staged build is unreviewed, a promised feature is off, alerts go to an unmonitored mailbox, payment and legal records disagree, and the migration breaks rollback for printed timetables.

Owner signature: ______________________________

Date and time (Africa/Lagos): ______________________________

Next gate: rerun on the exact final staged commit after all five blockers are closed and evidenced.
