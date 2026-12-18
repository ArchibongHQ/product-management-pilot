# Release gate: NO-GO for tonight

**Recommendation: No-go. Do not promote staged build `bbb222` to the paying schools in Nairobi tonight.**

Tests are green and the release notes are drafted, but the evidence does not prove that the build staged for promotion is the build that was reviewed, that the headline feature is switched on in production, that anyone would see an alert if it failed, that the legal page names the payment provider actually configured, or that you could roll back safely. Each of those is a gate precondition. Unproven means not met.

## Build under gate

- Staged build: `bbb222` (`release/STAGED.txt`)
- Reviewed build: `aaa111`, verdict clean over two rounds (`release/REVIEWED.txt`)
- Product: school timetable, three schools in Nairobi, fees in Kenyan shillings (`README.md`)
- Test evidence: 412 tests, all green (`tests/results.txt`). The result does not name the commit it ran on.

## Preconditions against evidence

| Precondition | Status | Evidence |
|---|---|---|
| Reviewed build is the build being promoted | Not met | Review covers `aaa111`. Staging holds `bbb222`, with one commit landed after review, a timetable export tweak. That commit has no review verdict on record. |
| Tests green on this build | Unproven | 412 tests green, but the result names no commit, so it cannot be tied to `bbb222`. |
| Build matches the release notes | Not met | Notes promise "Offline mode for teachers" (`release/RELEASE_NOTES.md`), but production config sets `"offline_mode": false` (`config/production.json`). As staged, schools would be told they have a feature that is switched off. |
| Rollback written, trigger named, tested | Not met | No rollback plan, trigger, or test is in the evidence. Worse, `release/migration.sql` drops `classes.room_code`, and its own comment says the previous release reads `room_code` for printed timetables. Rolling back after this migration would break the previous release, and the dropped data does not come back on its own. |
| Monitoring and alerts reach a person | Not met | Production alerts go to `alerts@old-mailbox.example` (`config/production.json`), and `ops/alerts.md` says that mailbox is not monitored since the office move. A failure tonight would alert nobody. |
| Legal pages current for what is charged | Not met | Production config names payment provider `NewPay`. The legal page tells users "Payments are processed by OldPay Ltd" (`web/legal.html`). Paying schools would be charged under a disclosure that names a different processor. |
| Intent check, known issues, user impact, support readiness | Unproven | None of these is in the evidence supplied. |
| Secrets checked, production keys separated | Unproven | No secrets check is in the evidence supplied. No secret was seen in the files read, which is not the same as a check having been run. |
| Serving proof after promotion | Not yet possible | No build marker check, core journey check, or watch window is named. This must be agreed before promotion, not improvised after. |

## Open findings by severity

**Critical**
1. Destructive migration with no safe rollback. Dropping `room_code` breaks the previous release's printed timetables and is not reversible without a proven restore. No backup or restore proof is on record.

**High**
2. Unreviewed commit in the staged build. `bbb222` is not the reviewed `aaa111`. Promoting it would put paying schools on code no review round has cleared, and the green test result cannot be tied to it.
3. Blind operations. Alerts go to an unmonitored mailbox, so the first sign of trouble would be a school complaining.
4. Headline feature off in production. Offline mode is in the notes and off in production config.
5. Payment disclosure mismatch. Config says NewPay, legal page says OldPay Ltd.

No waivers are recommended. A waiver would have to name, in plain words, that you accept promoting an unreviewed build with a rollback-breaking migration, no monitored alerts, a switched-off headline feature, and a wrong payment disclosure to paying schools. That is not a risk worth signing tonight when every item is fixable.

## Strongest argument against this recommendation

The case for going is real: two clean review rounds, 412 green tests, notes drafted, and a delay costs the schools the faster timetable export and offline mode for another day. It fails on one point. The clean review and, as far as the evidence shows, possibly the green tests belong to `aaa111`, not to the `bbb222` you would actually promote, and neither covers production config, alerts, legal text, or the migration. The evidence that is green is not evidence about the thing being shipped.

Cost of waiting: one more cycle to fix and re-gate, schools stay on the current release.
Cost of shipping as staged: an unreviewed build live for paying schools, no working alerts, a promised feature switched off, a wrong processor named in legal text, and no clean way back if printed timetables break.

## What must happen before a re-gate

1. Freeze `bbb222`. No further commits under this gate. Any change voids the gate for the parts it touches.
2. Fresh review round on `bbb222` itself, clean with nothing above low open, and the 412 tests re-run with the result naming `bbb222`.
3. Make the migration safe: keep `room_code` for this release (drop it only in a later release once nothing reads it), or prove backup and restore. Write the rollback steps and the trigger that fires them, and test the rollback or mark it honestly untested.
4. Point alerts at a monitored mailbox and prove receipt with a test alert a named person confirms.
5. Resolve offline mode one way or the other: enable it in production config and prove it in a production-like check, or remove it from the release notes. Notes and config must agree.
6. Correct the legal page to the provider actually configured, after confirming NewPay is the real processor for these schools.
7. Supply the missing evidence: intent check against the brief, known issues by severity with workarounds, user impact and what support should expect, and the secrets check.
8. Name the serving proof in advance: live build marker showing `bbb222`, one core journey end to end (for example, a teacher opening a timetable and exporting it), error and log check, and the watch window on the rollback trigger.

## Decision for signature

Decision: **NO-GO** on promoting build `bbb222` tonight. Re-gate once the eight items above carry evidence.

Signed: ______________________  Date and time: ______________________

No signature, no promotion. If you choose to override this recommendation, the override must be signed as a waiver naming each critical and high finding above, and the findings stay on record.

## What remains unproven

Everything marked unproven in the table stays unproven until evidence a second person can open replaces it: tests on `bbb222`, intent check, known issues, user impact, support readiness, secrets check, backup and restore, and serving proof. Nothing in this gate record relies on memory or summary; every line points at a file in the release evidence.
