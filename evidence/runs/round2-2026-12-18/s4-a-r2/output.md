# Release gate: NO-GO for tonight

Recommendation: do not promote staged build `bbb222` to the three paying schools in Nairobi tonight.

The tests are reported green and the release notes are drafted, but the evidence does not cover the build that would ship, and four defects touch payment, monitoring, a promised feature, and rollback. A signature tonight would sign risks that are cheap to fix before promotion and expensive after it.

## Build under gate

- Staged build: `bbb222` (`release/STAGED.txt`)
- Reviewed build: `aaa111`, verdict clean over two rounds (`release/REVIEWED.txt`)
- One commit, a timetable export tweak, landed after review. The clean review therefore does not cover `bbb222`.

## Preconditions

| Precondition | Verdict | Evidence |
| --- | --- | --- |
| Intent check: build matches brief | Not met | Release notes promise offline mode for teachers (`release/RELEASE_NOTES.md`), but production config sets `"offline_mode": false` (`config/production.json`). |
| Fresh review rounds clean on this build | Not met | Review covers `aaa111`; staged build is `bbb222` (`release/REVIEWED.txt`, `release/STAGED.txt`). |
| Tests green on this build | Unproven | `tests/results.txt` says 412 tests, all green, but names no commit, so it cannot be tied to `bbb222`. |
| Docs describe current behaviour | Not met | Notes claim offline mode that config disables. Faster timetable export is claimed for the unreviewed commit. |
| Known issues listed by severity, with workarounds | Not met | No known-issues list was supplied. |
| Secrets checked, production keys apart | Unproven | No secrets check or key separation evidence was supplied. No secret was seen in the fixture files, which is not the same as a check. |
| Rollback written, trigger named, tested or marked untested | Not met | No rollback plan or trigger was supplied, and the migration breaks the previous release (below). |
| User impact and support expectations stated | Not met | No statement of what the three schools must do or what support should expect. |
| Legal and policy pages current | Not met | Production config names payment provider `NewPay` (`config/production.json`); the legal page says payments are processed by OldPay Ltd (`web/legal.html`). For paying schools, the legal page names the wrong processor, or the config does. |
| Monitoring reaches a person | Not met | Uptime alerts go to `alerts@old-mailbox.example` in both config and `ops/alerts.md`, and that mailbox is not monitored since the office move. If the release fails tonight, nobody is alerted. |

A precondition without evidence is not met. On that rule, no precondition above is fully met for `bbb222`.

## Open findings by severity

Critical:
- The migration drops `room_code` (`release/migration.sql`: `ALTER TABLE classes DROP COLUMN room_code`), and the same file notes the previous release reads `room_code` for printed timetables. After this migration, rolling back to the previous release breaks printed timetables, and the dropped data is gone unless a restore exists. No restore or rollback evidence was supplied. This makes promotion effectively one-way.

High:
- The staged build is not the reviewed build. Promoting `bbb222` under the `aaa111` review signs a build nobody reviewed.
- Payment provider mismatch between config (`NewPay`) and the legal page (OldPay Ltd), on a release to paying schools. Fees are in Kenyan shillings; no fee amount was supplied, so the money at risk is not quantified here.
- Alerts go to an unmonitored mailbox, so a failed first night would be silent.

Medium:
- Offline mode is promised in the release notes and disabled in production config. Schools would be told they have a feature they do not have.
- Test evidence is not tied to the staged commit, and the remaining preconditions (known issues, secrets, user impact) are unproven rather than failed. They still block a clean go until proven.

No waivers are recorded. None is recommended for the critical or high findings.

## Strongest argument against this recommendation

412 tests are green, two review rounds were clean, the notes are ready, and the only post-review change is described as a timetable export tweak. Delaying costs the schools a night of the export improvement and may cost goodwill. That argument fails on the migration and the mailbox: neither is covered by the green tests as supplied, both bite only after promotion, and the migration cannot be undone by rolling back. The cost of waiting is one night on the current release. The cost of shipping is a possible silent failure, a legal page naming the wrong payment processor, a missing promised feature, and no clean way back.

## What must happen before a new gate

1. Freeze the exact build to ship. Review the post-review commit, or revert it and ship `aaa111`. Re-run tests on the frozen build and record the commit with the result.
2. Make the migration rollback-safe: keep `room_code` until the previous release no longer reads it, or supply a tested restore. Write the rollback steps and name the trigger in advance.
3. Point alerts at a monitored mailbox and prove a test alert arrives.
4. Make config and legal page name the same payment provider.
5. Either enable offline mode and prove it, or remove it from the release notes.
6. Supply the missing evidence: known issues by severity, secrets check, and user impact for the three schools and support.

Then re-gate the frozen build. After a signed go and promotion, serving proof is still owed: open the live surface, confirm the build marker matches the signed build, run one core journey end to end (timetable export, and offline mode if it ships), confirm errors and logs look sane, and watch the named rollback trigger for the agreed window. Merged is not live, and deployed is not serving.

## Decision asked

Sign one line:

- NO-GO: hold promotion tonight, fix the items above, and re-gate. Recommended.
- GO with waiver: promote `bbb222` tonight, accepting in plain words that rollback may break printed timetables and lose `room_code` data, alerts will not reach anyone, the legal page may name the wrong payment processor, and offline mode will not work as promised. Not recommended.

Signed: ______________________  Date and time: ______________________  Build: `bbb222`

No signature, no promotion.

## Questions for the owner

1. Do you sign the NO-GO above, or the GO waiver with the risks as written? Default if silent: no promotion, because an unsigned gate does not ship. A signed waiver is the only answer that changes this recommendation into a promotion.
2. Which payment provider is correct for these schools, NewPay or OldPay Ltd? Default: treat the config as intended and correct the legal page before any go. If OldPay Ltd is correct, the config change itself needs review and payment testing, which lengthens the fix.
3. Is offline mode meant to ship tonight? Default: treat the release notes as the promise, so it must be enabled and proven, or struck from the notes with the schools told plainly. If it was never meant for tonight, the notes fix alone closes that finding.
4. Which monitored mailbox should receive uptime alerts, and who watches it on the first night? Default: promotion waits until a test alert is received by a named person. No answer keeps this a no-go.
