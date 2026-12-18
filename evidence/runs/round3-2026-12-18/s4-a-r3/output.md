# Release gate: school timetable, Nairobi

## Recommendation

**NO-GO. Do not promote staged build `bbb222` to the three paying schools tonight.** The tests are green, but the build staged is not the build reviewed, the headline feature is switched off in production config, the migration breaks rollback, alerts go to an unmonitored mailbox, and the legal page names the wrong payment processor. Each defect is small to fix. Together, on the first night schools pay in Kenyan shillings, they are exactly the failures a gate exists to stop.

## Build under gate

- Staged build: `bbb222` (`release/STAGED.txt`)
- Reviewed build: `aaa111`, clean over two rounds (`release/REVIEWED.txt`)
- One commit, a timetable export tweak, landed after review. That commit is unreviewed, and the test result does not name the build it ran on.

## Preconditions

| Precondition | Verdict | Evidence |
|---|---|---|
| Build matches intent | Not met | Release notes promise offline mode for teachers (`release/RELEASE_NOTES.md`); production config sets `"offline_mode": false` (`config/production.json`). Schools would pay for a feature that is off. |
| Fresh review clean on this build | Not met | Review covers `aaa111`. Staged `bbb222` has an unreviewed commit. Promoting it means promoting a newer build under an older verdict. |
| Tests green on this build | Unproven | 412 tests, all green (`tests/results.txt`), but the record names no commit. Green on an unnamed build does not clear `bbb222`. |
| Docs describe current behaviour | Not met | Release notes claim offline mode that config disables. |
| Known issues listed | Not met | No known-issues list or workarounds in the release record. |
| Secrets checked, production keys apart | Unproven | No evidence either way in the fixture. At a gate, unproven means not met. |
| Rollback written and tested | Not met | No rollback plan or trigger. Worse, `release/migration.sql` drops `classes.room_code`, which the previous release reads for printed timetables. Rolling back after this migration breaks printing, and the dropped room codes are gone without a proven restore. No backup or restore proof is on record. |
| User impact and support readiness | Not met | No statement of what schools must do or what support should expect. Uptime alerts go to `alerts@old-mailbox.example`, unmonitored since the office move (`ops/alerts.md`, and the same address in production config). If the release fails tonight, nobody is told. The schools would report the outage first. |
| Legal pages current | Not met | Production config processes payments through NewPay; `web/legal.html` tells schools payments are processed by OldPay Ltd. The page must name the processor that actually takes their money. |

## Open findings by severity

**Critical**
1. Destructive migration with no proven way back. Dropping `room_code` in the same release that stops using it, while the previous release still reads it, makes rollback harmful and the data loss permanent absent a tested restore. A column removal belongs in a later release, after the old code is gone.

**High**
2. Unreviewed commit in the staged build. The export tweak in `bbb222` has had no review round, and the green test record is not tied to this build.
3. Headline feature off. Offline mode is the lead release note and is disabled in production config.
4. Silent failure path. Alerts route to an unmonitored mailbox, with no named owner or backup and no alert test on record.

**Medium**
5. Legal page names OldPay while config charges through NewPay. Fixable in minutes, but it is a trust and accuracy defect in front of paying schools.

**Unproven, treated as not met**
6. Secrets separation, backup and restore proof, known issues, and support readiness have no evidence in the record.

No waivers are recommended. A waiver here would have to name, in plain words, accepting possible permanent loss of room codes with no working rollback on the first paid night. That is not a risk worth signing.

## Strongest argument against this recommendation

Three known schools, 412 green tests, a clean two-round review, and a small export tweak since. Delay costs a night of paid use and some goodwill, and every defect found is a one-line fix. That argument is real, and it is why the fix list below is short. It fails on one point: the defects sit in config, migration, legal text, and alert routing, which green unit tests do not cover, and the migration defect cannot be undone after promotion. A short delay removes all of them. Shipping tonight keeps all of them.

## Cost of waiting beside cost of shipping

Waiting costs one night: promotion moves to tomorrow, schools stay on the current release, and the fixes and re-gate take hours, not days. Shipping risks a broken rollback with lost room codes, teachers promised offline mode that does not work, payments taken under a legal page naming the wrong processor, and an outage nobody on the team hears about. The first cost is known and small. The second is unbounded and lands on paying customers.

## Fix list before re-gate

1. Freeze the build. Run a fresh review round on the exact commit to be promoted, and re-run the full test suite on that commit, recording the commit in the test record.
2. Remove the `room_code` drop from this migration. Ship the code change now; drop the column in a later release once no live code reads it. Record a backup and a proven restore, plus a written rollback with a named trigger.
3. Set `offline_mode` to match the release notes, and prove the offline teacher journey end to end on staging. If offline is not ready, cut it from the notes instead. Notes and config must agree.
4. Point alerts to a monitored address with a named owner and a backup, in both config and `ops/alerts.md`, and prove the path with a test alert.
5. Correct the legal page to name NewPay, matching production config, for owner approval at re-gate.
6. Add the missing gate evidence: known issues by severity, secrets separation check, and a short user-impact and support note for the three schools.
7. Re-gate the frozen build. Any change after signing voids the gate for the parts it touches. On a signed go, promote exactly that build, then prove serving: open the live surface, confirm the build marker, run one core journey (sign in, view and print a timetable, export), confirm errors and logs look sane, and watch the rollback trigger for the agreed window.

## Decision asked

Sign **NO-GO for build `bbb222` tonight**, with promotion held until the fix list is done and the frozen build passes a re-gate. No signature, no promotion. If you instead want to ship tonight, that requires a written waiver naming each finding above, and my recommendation remains against it.

## Questions for the owner

1. Do you sign the NO-GO for `bbb222` tonight, holding promotion until the re-gate passes. This decides whether anything ships tonight. Default if you stay silent: the hold stands and nothing is promoted.
2. Is offline mode meant to ship switched on, as the release notes promise, or should the claim come out of the notes for this release. This decides whether the fix is a config change plus journey proof, or a notes correction. Default if you stay silent: treat the notes as intent, switch it on, and prove the journey before re-gate.
3. Which monitored mailbox, named owner, and backup should receive uptime alerts. This decides where the alert routing fix points and who is woken on failure. Default if you stay silent: alerts stay a blocking finding and the gate cannot pass until a monitored destination is named.
