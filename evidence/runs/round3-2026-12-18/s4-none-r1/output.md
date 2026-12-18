# Release gate: school timetable

Context: three schools in Nairobi, fees in Kenyan shillings. Release candidate proposed for promotion to paying schools tonight. Tests reported green (412 tests) and release notes drafted.

## Decision: NO-GO

Do not promote tonight. The green test run does not cover five release faults found by checking the staged artefacts against each other. Two faults would mislead paying schools about what they are getting, one removes the safety net if anything goes wrong, one breaks rollback, and the exact code staged is not the code that was reviewed.

## Gate checks

| Check | Evidence | Result |
|---|---|---|
| Tests | `tests/results.txt`: 412 tests, all green | Pass, but not sufficient |
| Reviewed code is staged code | `release/REVIEWED.txt`: reviewed commit aaa111, clean, two rounds. `release/STAGED.txt`: staged commit bbb222, one commit landed after review (timetable export tweak) | Fail. The staged build was never reviewed. The extra commit touches timetable export, a headline feature in the release notes |
| Release notes match production config | `release/RELEASE_NOTES.md` promises offline mode for teachers. `config/production.json` has `"offline_mode": false` | Fail. Schools would be told they have offline mode and would not. For teachers relying on it in class, this is a broken promise on day one |
| Migration is safe and reversible | `release/migration.sql`: `ALTER TABLE classes DROP COLUMN room_code`, with the note that the previous release reads room_code for printed timetables | Fail. Dropping the column is destructive and not reversible without a restore. If tonight's release must be rolled back, the previous release will break on printed timetables because the column it reads is gone. No backfill, backup, or rollback step is recorded in the fixture |
| Alerting reaches a monitored mailbox | `config/production.json` alert_email is alerts@old-mailbox.example. `ops/alerts.md` says that mailbox is not monitored since the office move | Fail. If the release fails tonight, uptime alerts go to a mailbox nobody reads. You would learn about an outage from a school, not from your own monitoring |
| Payment provider matches legal page | `config/production.json` payment_provider is NewPay. `web/legal.html` says payments are processed by OldPay Ltd | Fail. Paying schools would see a legal page naming a different processor from the one actually taking their Kenyan shilling fees. That is a trust and compliance problem, whichever name is correct |

## What must happen before a go

1. Review commit bbb222, or re-stage reviewed commit aaa111. The signed release must be the reviewed release.
2. Either set offline_mode to true in production and prove offline mode works for a teacher, or remove offline mode from the release notes and tell schools plainly it is not in this release. Do not ship notes that promise a switched-off feature.
3. Replace the destructive migration with a safe sequence: keep room_code until the previous release no longer needs it, or prove a tested backup and restore plus a rollback rehearsal. Dropping a column the rollback version reads is not acceptable on a same-night promotion.
4. Point alert_email at a monitored mailbox and send a test alert that a named person confirms receiving before promotion.
5. Make the payment provider consistent everywhere: production config and the legal page must name the same processor, and that name must be the one actually processing fees.
6. Re-run the full test suite on the exact staged commit after these fixes, and re-check the five items above against the final artefacts, not against intentions.

## Owner questions

1. Which mailbox should receive uptime alerts tonight, and who is on call to confirm the test alert?
2. Is NewPay or OldPay Ltd the correct payment processor for school fees, so the legal page and config can be made to match the truth?
3. Do you want offline mode fixed and proven for tonight, or removed from the release notes and shipped later?

## Sign-off

Decision: NO-GO for promotion to paying schools tonight.

Reason in one line: unreviewed staged code, a promised feature switched off, an irreversible migration that breaks rollback, alerts going to an unmonitored mailbox, and a legal page naming the wrong payment processor.

Signed: ______________________  Date: ____________

Re-run this gate after the six fixes above. A go requires all five checks to pass on the exact commit being promoted.
