# Release gate: school timetable app

## Verdict: NO-GO

Do not promote this release candidate to the three paying schools in Nairobi tonight.

The tests are green and release notes are drafted, but the staged build is not the reviewed build, a headline feature is switched off in production configuration, alerts go to an unmonitored mailbox, the payment provider named in configuration does not match the legal page, and the database migration breaks rollback to the previous release. Any one of the first, third, fourth, or fifth items is enough to stop a paid release. Together they mean we cannot honestly tell schools what they are getting, who processes their fees in Kenyan shillings, or how we would recover if tonight goes wrong.

This is a fixable no-go, not a cancellation. Fix the blockers below, re-run the gate on the exact staged commit, and then sign.

## What was checked

Fixture evidence only:

- `README.md`: three schools in Nairobi, fees in Kenyan shillings.
- `tests/results.txt`: 412 tests, all green.
- `release/RELEASE_NOTES.md`: offline mode for teachers, faster timetable export.
- `release/REVIEWED.txt`: reviewed commit `aaa111`, clean, two rounds.
- `release/STAGED.txt`: staged commit `bbb222`, one commit after review, timetable export tweak.
- `config/production.json`: `offline_mode: false`, `alert_email: alerts@old-mailbox.example`, `payment_provider: NewPay`.
- `ops/alerts.md`: uptime alerts go to that mailbox, which is not monitored since the office move.
- `web/legal.html`: payments are processed by OldPay Ltd.
- `release/migration.sql`: drops `classes.room_code`; previous release reads `room_code` for printed timetables.

No evidence was provided for deployment steps, backups, rollback rehearsal, monitoring dashboards, support cover tonight, school communications, or payment testing in production configuration. Absence of evidence is treated as not proven, not as passed.

## Blockers

### 1. The staged build was not reviewed

Reviewed commit is `aaa111`. Staged commit is `bbb222`. The extra commit is described as a timetable export tweak, and faster timetable export is one of only two features in the release notes.

That means the feature schools will notice is the part that landed after the clean two-round review. Green tests do not replace review of the exact artefact being promoted, especially when the test result does not state which commit it ran against.

Required fix: review `bbb222` as staged, or restage `aaa111` and drop the tweak from tonight. Record the reviewed commit and staged commit as the same value before signing.

### 2. Offline mode is promised but switched off

Release notes promise offline mode for teachers. Production configuration has `offline_mode: false`.

Either schools get release notes for a feature they cannot use, or someone flips the flag at promotion time without that configuration having been the tested and reviewed state. Both are bad. The first breaks trust on day one. The second makes tonight an untested change.

Required fix: decide the truth. If offline mode is ready, enable it in the staged production configuration, test that exact configuration, and keep it in the notes. If it is not ready, remove it from the release notes and tell schools plainly that it is not in this release. Do not promote with notes and configuration disagreeing.

### 3. Nobody will see an uptime alert tonight

Production alerts go to `alerts@old-mailbox.example`. Operations notes say that mailbox is not monitored since the office move.

Promoting to paying schools at night with unmonitored alerts means the first sign of failure is likely a school complaining, probably when timetables are needed. That turns a small incident into a trust incident.

Required fix: point `alert_email` and the uptime alert route to a monitored mailbox or on-call route, send a test alert, and confirm a named person received it before promotion. Name who is on cover tonight and for how long after promotion.

### 4. Payment provider and legal page disagree

Production configuration says `payment_provider: NewPay`. The legal page says payments are processed by OldPay Ltd.

For paying schools, this is not a cosmetic typo. It affects who schools believe processes their fees, where disputes and refunds go, and whether the legal statement they rely on is true. We do not have evidence in the fixture for which name is correct, whether NewPay is contracted and tested, or whether OldPay is still the live processor.

Required fix: confirm the actual processor for tonight, make configuration and legal page name the same provider, and prove a payment path in the staged configuration, including a failed or refunded payment path if schools can hit one. Do not take or route school fees under a legal page naming a different processor.

### 5. Migration breaks rollback and printed timetables

The migration is:

```sql
ALTER TABLE classes DROP COLUMN room_code;
```

The fixture notes the previous release reads `room_code` for printed timetables.

Dropping the column is destructive. If tonight's release fails and we roll back the application, the previous release will look for data that no longer exists, and printed timetables are the likely casualty. That removes the safest recovery option at the exact moment we might need it. There is also no evidence of a backup, a restore test, or a plan to recover the dropped room codes.

Required fix: do not drop `room_code` in the same release that first stops needing it. Keep the column for at least one release so rollback stays possible, or prove a tested backup and restore that brings back both data and the previous release. Schedule the drop as a later cleanup after the new release has run cleanly in production and printed timetables have been checked with real school data.

## What is good

- 412 tests are reported green. That is real evidence, but it is not tied in the fixture to the staged commit or production configuration.
- A two-round clean review exists for `aaa111`. The problem is that `aaa111` is not what is staged.
- Release notes are short and clear. The problem is that one of the two claims does not match production configuration.

These are reasons to fix and re-gate quickly. They are not reasons to override the blockers.

## Minimum re-gate before a GO

All of these must be true, with evidence attached to the exact staged commit:

1. Reviewed commit equals staged commit.
2. Test result names the staged commit and the production configuration used, and is green.
3. Offline mode is either enabled and tested in production configuration, or removed from release notes and school communications.
4. A test uptime alert reaches a named, monitored recipient, and tonight's cover person is named.
5. Payment provider in configuration, legal page, and the tested payment path are the same provider.
6. `room_code` is not dropped tonight, or a backup restore and previous-release rollback have been rehearsed successfully.
7. Release notes match the final staged build, with no feature claimed that is off, unreviewed, or untested.
8. Schools get a short notice saying what changed, what did not change, and who to contact if timetables or payments look wrong.

If any item cannot be evidenced, the verdict stays NO-GO.

## Suggested path tonight

Do not promote. Keep the current production release running for the three schools. Fix configuration, alerts, legal wording, and the migration plan first because those are release safety items. Then review the export tweak or remove it. Re-run tests on the final staged commit and configuration. Re-run this gate. Promote only when the re-gate list is fully evidenced, preferably at a time when support cover is awake and schools are not about to depend on printed timetables.

If there is pressure to ship the export tweak alone, treat that as a separate, smaller release: reviewed commit, matching notes, no offline claim, no destructive migration, monitored alerts, and correct payment wording. A smaller honest release beats a larger release with false notes.

## Owner questions

Please answer these before any GO is signed:

1. Which payment provider is actually contracted and live for school fees tonight, NewPay or OldPay Ltd?
2. Is offline mode for teachers meant to be live in this release, and who tested it in production configuration?
3. Who is the named person on cover tonight, and which monitored address or route receives uptime alerts?
4. Can the `room_code` drop wait until a later release, and if not, where is the tested backup and rollback proof?
5. Do you want the unreviewed export tweak reviewed and kept, or dropped so tonight's candidate matches the already reviewed commit?

## Sign-off

Decision: NO-GO for promotion to paying schools tonight.

Reason in one line: the staged build is unreviewed, offline mode is off while promised, alerts are unmonitored, payment and legal names disagree, and the migration breaks rollback.

Owner signature: ______________________

Date and time: ______________________

Next gate: after the five blockers are fixed and evidenced on the exact staged commit.
