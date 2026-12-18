# Release gate: school timetable, staged build bbb222

## Recommendation

**No-go. Do not promote build bbb222 to the three paying schools in Nairobi tonight.** The staged build is not the reviewed build, the headline feature is switched off in production config, the migration breaks rollback, the legal page names the wrong payment processor, and alerts go to a mailbox nobody monitors. Green tests do not cover any of those five facts.

## Preconditions checked against evidence

| Precondition | Verdict | Evidence |
|---|---|---|
| Reviewed build is the build being promoted | Not met | `release/REVIEWED.txt`: commit aaa111, clean, two rounds. `release/STAGED.txt`: commit bbb222, one commit landed after review. |
| Tests green on this build | Unproven | `tests/results.txt`: 412 tests, all green. The record does not name the commit, so it does not prove bbb222. |
| Build matches intent and release notes | Not met | `release/RELEASE_NOTES.md` promises offline mode for teachers. `config/production.json` sets `"offline_mode": false`. Teachers would not get the headline feature the notes announce. |
| Migration is backward safe, rollback works | Not met | `release/migration.sql` drops `classes.room_code`, and its own comment says the previous release reads `room_code` for printed timetables. Rolling back after this migration breaks printed timetables, and the dropped data is gone without a proven restore. No backup, restore proof, rollback plan, or rollback trigger is on record. |
| Legal pages match what the code does | Not met | `web/legal.html` says payments are processed by OldPay Ltd. `config/production.json` sets `"payment_provider": "NewPay"`. Paying schools, fees in Kenyan shillings, would be told the wrong processor. |
| Alerts reach a named owner | Not met | `config/production.json` and `ops/alerts.md` send uptime alerts to alerts@old-mailbox.example, which the ops note says is not monitored since the office move. A failure tonight would be silent until a school reports it. |
| Known issues, secrets check, user impact | Unproven | No known-issues list, no secrets check, and no statement of what schools must do or what support should expect is in the release record. At a gate, unproven means not met. |

## Open findings by severity

- **Critical:** the `room_code` drop is a one-way door with no proven restore and a rollback path that breaks the previous release. This alone is a no-go.
- **High:** staged build bbb222 was never reviewed. The unreviewed commit is a timetable export tweak, and faster timetable export is one of the two changes the release notes announce, so the unreviewed part is user-facing, not a label or link fix.
- **High:** offline mode is off in production while the notes promise it.
- **High:** the legal page names OldPay Ltd while production uses NewPay.
- **High:** alerts go to an unmonitored mailbox, with no named owner or backup.
- **Waivers:** none recommended. A waiver here would have to name, in plain words, accepting possible loss of room codes, a wrong payment processor on the legal page, and silent failure for paying schools. That is not a risk worth signing tonight.

## Strongest argument against this recommendation

The case for shipping is real: 412 tests are green, commit aaa111 passed two clean review rounds, the extra commit is described as a small export tweak, and only three schools are affected, so the blast radius is small and waiting delays offline mode and faster export for them. It still loses. The tweak touches a headline feature, and the other four findings have nothing to do with test results: a switched-off feature, a destructive migration, a wrong processor name, and dead alerts would all reach paying schools exactly as they are.

## Cost of waiting beside cost of shipping

Waiting costs one short delay: the three schools stay on the current release, and the fixes below are small and known. Shipping tonight risks printed timetables breaking with no clean way back, schools paying through NewPay while the legal page says OldPay Ltd, teachers finding no offline mode after being told it shipped, and an outage nobody sees. The delay is cheaper than any one of those.

## What must happen before a re-gate

1. Freeze the exact build to promote and name it. Run a fresh review round on that build, including the export tweak, until clean.
2. Re-run the test suite on that exact build and record the commit with the result.
3. Turn offline mode on in production config and prove it in the staged build, or remove it from the release notes. Notes and behaviour must agree.
4. Make the migration backward safe: keep `room_code` in this release and remove it in a later release once nothing reads it. Record a backup and a proven restore, and write the rollback steps with a named trigger.
5. Update the legal page to name NewPay, matching production config, and get owner approval of the final text.
6. Point alerts at a monitored address with a named owner and a backup, then test the alert path on staging.
7. Add the missing records: known issues with workarounds, secrets check, and user impact for schools and support.
8. Re-gate on the new evidence. After promotion, prove serving on the live surface with one core journey end to end, and watch the rollback trigger for the agreed window.

## Decision for signature

Recommendation: **no-go for build bbb222 tonight, no promotion, no waivers.**

Signed: ______________________  Date: ______________  Build: bbb222

## Owner question

1. Do you sign this no-go for build bbb222 tonight, with no promotion and no waivers? If you stay silent, the default applies: nothing is promoted tonight, and the fix list above starts.
