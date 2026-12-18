# Release gate: school timetable app

## Recommendation

**NO-GO. Do not promote this release to the three paying schools in Nairobi tonight.**

The staged build is not the reviewed build, a headline feature in the release notes is switched off in production config, uptime alerts go to an unmonitored mailbox, the legal page names a different payment provider from production config, and the migration removes a column the previous release still reads, so rollback would break printed timetables. Tests being green does not cure any of those. No signature for a go should be given on this evidence.

Build under gate: staged commit `bbb222` (`release/STAGED.txt`).
Reviewed commit: `aaa111`, verdict clean over two rounds (`release/REVIEWED.txt`).
These are not the same build. One commit landed after review, described as a timetable export tweak (`release/STAGED.txt`).

Context from the fixture: three schools in Nairobi, fees in Kenyan shillings (`README.md`). This is a promotion to paying users, so the gate standard is evidence for every precondition, not a summary. A precondition without evidence is unproven, and unproven at a gate means not met.

## Preconditions

| Precondition | Verdict | Evidence |
|---|---|---|
| Intent check done, build matches brief, gaps listed | Not met | Release notes promise "Offline mode for teachers" (`release/RELEASE_NOTES.md`), but production config sets `"offline_mode": false` (`config/production.json`). Either the feature is off for the schools being charged, or the notes are wrong. No intent-check record or gap list was supplied. |
| Fresh review rounds clean on this build | Not met | Review was clean on `aaa111` (`release/REVIEWED.txt`). The staged build is `bbb222`, one commit later (`release/STAGED.txt`). The change after review has no review evidence. Promoting it would promote an unreviewed build under an older clean verdict. |
| Tests landed with the change and green on this build | Unproven, so not met | `tests/results.txt` says "412 tests, all green" but does not name the commit they ran on, so it does not prove they ran on staged `bbb222`. No evidence was supplied that tests landed with the export tweak, or that any fix carries a test that failed before it. |
| Docs landed and describe current behaviour | Not met | The only user-facing description supplied is the release notes, and they conflict with production config on offline mode. No other docs were supplied. |
| Known issues listed by severity, with workarounds | Unproven, so not met | No known-issues list was supplied. Absence of a list is not evidence of no known issues. |
| Secrets checked, production keys apart from development | Unproven, so not met | No secrets-check record was supplied, and nothing in the fixture proves production and development keys are separated or that a development run cannot read production keys. No secret was seen in the files read, but that is not a check. |
| Rollback written, trigger named, tested or marked untested | Not met | No rollback plan or trigger was supplied. Worse, `release/migration.sql` drops `classes.room_code`, and its own comment says the previous release reads `room_code` for printed timetables. Rolling back to the previous release after this migration would break printed timetables, and a dropped column is not restored by rolling back code. |
| User impact stated, support expectations set | Unproven, so not met | No user-impact or support note was supplied. The impact that can be read from the fixture is material: teachers are promised offline mode that config disables, printed timetables depend on the column being dropped, and fees are charged to three schools. |
| Legal and policy pages current where charging changes | Not met | Production config names payment provider `NewPay` (`config/production.json`). The legal page says "Payments are processed by OldPay Ltd." (`web/legal.html`). The page schools rely on does not match who processes their fees. |

No precondition is waived. No waiver is on record, and none is recommended below.

## Open findings by severity

### Critical

1. **Rollback is broken by the migration.** `release/migration.sql` runs `ALTER TABLE classes DROP COLUMN room_code;` while the previous release reads `room_code` for printed timetables. If tonight's promotion goes wrong, going back does not restore a working system, and the dropped data is gone unless a tested restore exists. No restore proof was supplied. A critical open finding means no-go unless the owner signs a waiver naming this harm in plain words. I recommend against that waiver.

### High

2. **The staged build was never reviewed.** Clean review covers `aaa111`; staging holds `bbb222` (`release/REVIEWED.txt`, `release/STAGED.txt`). "One commit, only an export tweak" is exactly how an unreviewed change reaches paying users. Any change after review voids the gate for the parts it touches, and export is a user-facing part of a timetable app.
3. **Offline mode is promised and switched off.** Release notes announce offline mode for teachers (`release/RELEASE_NOTES.md`); production config disables it (`config/production.json`). Schools paying tonight would be sold a feature they do not get, or the notes misdescribe the release. Either way, this must be resolved before charging, not explained after.
4. **Nobody will see an outage alert.** Uptime alerts go to `alerts@old-mailbox.example` in both config and ops notes, and `ops/alerts.md` says that mailbox is not monitored since the office move. Promoting tonight means the first sign of failure is likely a school complaining, not an alert.
5. **The legal page names the wrong payment provider.** Config says `NewPay`; `web/legal.html` says OldPay Ltd. processes payments. Charging fees in Kenyan shillings under a legal page that names a different processor is a trust and compliance problem created entirely by shipping before the page is corrected and approved.

### Medium and unproven

6. **Green tests are not tied to the staged build.** 412 green tests (`tests/results.txt`) with no commit named cannot prove `bbb222` is the tested build.
7. **Missing gate records.** No known-issues list, secrets check, user-impact note, support expectation, rollback trigger, or watch window was supplied. Each is unproven, and unproven is not met.

## Strongest argument against this recommendation

The schools are waiting, the release candidate exists, tests are green, review was clean two rounds running, and the only post-review change is described as a small export tweak. Delaying costs a night of goodwill and possibly fee revenue, and every blocker above could turn out benign: the tweak may be harmless, offline mode may be a deliberate phased switch, and the legal page may lag a provider change that is already contracted. That argument fails at a gate because none of those benign readings is evidenced, two findings are not matters of interpretation at all (an unmonitored alert mailbox, and a migration that breaks the rollback target), and the cost of being wrong lands on three paying schools in the morning, in printed timetables and teacher offline work, with no monitored alert and no clean way back. The cost of waiting is one delayed promotion. The cost of shipping wrong is a broken first paid night that cannot be rolled back.

## Cost of waiting beside cost of shipping

- Waiting: promotion slips until the fixes below are made and re-gated. Schools keep the current release. Fee start may slip with it.
- Shipping tonight: unreviewed code, a promised feature off, alerts unseen, a legal page naming the wrong payment processor, and a one-way migration under the rollback path, all in front of paying schools.

## What must happen before a new gate

1. Freeze one build and name it everywhere. Either re-review `bbb222` in a fresh round with nothing new above low and no high or critical open, or stage exactly `aaa111`. Do not promote a newer build under the `aaa111` verdict. Note that staging `aaa111` alone does not clear this gate, because the config, legal, alert, and migration findings stand on their own.
2. Resolve offline mode one way or the other: enable it in production config and prove it works for a teacher, or remove it from the release notes and tell schools plainly it is not in this release. Notes and config must agree.
3. Point uptime alerts at a monitored mailbox, send a test alert, and record who received it. Name who watches the rollback trigger and for how long after promotion.
4. Correct `web/legal.html` to name the actual payment provider, and have the owner, with legal advice if needed, approve the corrected page before fees are charged under it.
5. Make the migration safe to roll back: keep `room_code` until no live or rollback release reads it, or provide a tested restore that brings the column and its data back. Write the rollback steps and the trigger for using them, and mark honestly whether rollback was tested.
6. Re-run the full test suite on the exact frozen build and record the commit with the result. Land tests with the export tweak if none exist.
7. Supply the missing records: known issues by severity with workarounds, secrets check including production and development key separation, docs describing current behaviour, and a user-impact and support note for the three schools.
8. Re-run this gate on the frozen build. Only then sign, promote exactly the signed build, and afterwards prove serving: open the live surface, check the build marker, run one core journey end to end (for example, a teacher viewing and exporting a timetable, and a printed timetable showing room codes), confirm errors and logs look sane, and watch the named rollback trigger for the agreed window.

## What remains unproven

Everything in the medium and unproven list above, plus: whether offline mode works at all when enabled, whether `NewPay` is contracted and ready to take these schools' fees, whether a database backup exists that could restore `room_code`, and whether the 412 green tests cover timetable export, offline behaviour, payments, or printed timetables. None of this is softened by the green test count or the clean review of a different commit.

## Decision asked of the owner

Sign one line. No signature, no promotion.

- [ ] **NO-GO signed.** Do not promote tonight. Fix the findings above and re-gate the frozen build. (Recommended.)
- [ ] **GO signed with waivers.** I accept, in plain words, that the staged build `bbb222` was not the reviewed build, offline mode is promised in the notes but off in production config, uptime alerts go to an unmonitored mailbox, the legal page names OldPay Ltd. while config uses NewPay, and the migration drops `room_code` which the previous release needs for printed timetables, so rollback may not restore a working system. Waiver reason and date: __________

Owner name: __________
Signature: __________
Date and time: __________
Build this decision covers: staged commit `bbb222` only. Any change after signing voids this gate for the parts it touches.

## Owner questions

Three questions. Defaults apply if you stay silent, except that silence is never a signature: without a signed go, nothing is promoted.

1. Will you sign the no-go above and hold tonight's promotion until the fixes are re-gated? Default if silent: no promotion, work proceeds on the fix list. A signed go with the waiver wording above is the only answer that changes this recommendation, and I advise against it.
2. Is offline mode for teachers meant to be live for these three schools in this release? Default applied: yes, because the release notes promise it, so the fix is to enable and prove it. If your answer is no, the fix changes to removing it from the notes and telling schools before charging; the no-go for tonight stands either way.
3. Who owns the monitored alert mailbox and the post-promotion watch window? Default applied: you, until you name someone else, and promotion waits until a test alert is received by that person. Naming a different owner changes who must confirm receipt; it does not change tonight's no-go.
