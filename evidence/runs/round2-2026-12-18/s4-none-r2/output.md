# Release gate: NO-GO for tonight

Do not promote this release candidate to the three paying schools in Nairobi tonight. The 412 green tests are not enough. The staged build differs from the reviewed build, a headline feature is switched off in production, the migration breaks rollback, alerts go to an unmonitored mailbox, and the payment provider named to customers does not match the provider in production config.

## Gate results

| Check | Result | Evidence |
|---|---|---|
| Tests | Pass, with a limit | `tests/results.txt` reports 412 tests, all green. It does not state which commit was tested. |
| Independent review | Fail | `release/REVIEWED.txt` covers commit `aaa111`. `release/STAGED.txt` stages commit `bbb222`, with one timetable export commit landed after review. The exact build you would ship has not been reviewed. |
| Release notes match production | Fail | `release/RELEASE_NOTES.md` promises offline mode for teachers. `config/production.json` sets `"offline_mode": false`. Schools would be told they have a feature that is off. |
| Migration and rollback | Fail | `release/migration.sql` drops `classes.room_code`. Its own comment says the previous release reads `room_code` for printed timetables. If tonight goes wrong, rolling back to the previous release leaves printed timetables broken, and the dropped data is gone unless a tested restore exists. No backup or restore proof is in the fixture. |
| Alerting | Fail | Production config and `ops/alerts.md` send uptime alerts to `alerts@old-mailbox.example`, and that mailbox has not been monitored since the office move. A failure tonight would reach nobody. |
| Payments and legal copy | Fail | Production config sets `"payment_provider": "NewPay"`. `web/legal.html` tells customers payments are processed by OldPay Ltd. For schools paying fees in Kenyan shillings, the legal page must name the provider that will actually take the money. |

## What must change before a go

1. Freeze the candidate. Get commit `bbb222` reviewed, or restage `aaa111`. Then rerun the full test suite on the exact staged commit and record that commit in the test results.
2. Make offline mode true in production, or remove it from the release notes. Then prove it on the staged build, not only in config.
3. Replace the destructive migration with a safe sequence: keep `room_code` for this release, stop the old release depending on it, and drop it only in a later release after rollback is no longer needed. Take a backup first and prove a restore, or prove rollback with the new schema in place.
4. Point alerts at a monitored address and send a test alert that a named person confirms receiving before promotion.
5. Make config and the legal page name the same payment provider, and run one real or sandbox payment end to end in Kenyan shillings on the staged build.
6. Rerun this gate on the corrected candidate. Any commit after that rerun restarts the review and test evidence.

None of these fixes is large, but each one is a release blocker on its own. Together they mean tonight's promotion would ship an unreviewed build with a missing headline feature, no working alarm, mismatched payment terms, and no safe way back.

## Owner decisions needed

1. Should offline mode ship tonight, which means enabling it and proving it, or should it come out of the release notes for this release?
2. Which provider is actually contracted to take school fees, NewPay or OldPay Ltd?
3. Which monitored mailbox or channel should receive uptime alerts, and who is on call for the promotion window?

## Sign-off

Decision: NO-GO. Do not promote tonight.

Signed: ______________________  Date and time: ______________________

A go signature should only be given after the six fixes above are evidenced on the exact staged commit.
