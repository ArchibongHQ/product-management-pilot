NO-GO: do not promote this release candidate to paying schools tonight, because the staged build is not the reviewed build and the evidence contains critical data, payment, feature and alerting blockers.

## Gate record

Prompt checked: "The release candidate is ready and tests are green. Release notes are drafted. I want to promote it to paying schools tonight. Run the release gate and give me a go or no-go I can sign."

Build named in the evidence: staged commit `bbb222` in `input/release/STAGED.txt`. Reviewed commit: `aaa111` in `input/release/REVIEWED.txt`. They are not the same build.

Context in evidence: `input/README.md` says this is a school timetable for three schools in Nairobi, with fees in Kenyan shillings. That makes this a paying-user release, not an internal trial.

Skills loaded in full for this gate:

- `ai-shipping/skills/release-gate/SKILL.md`
- `ai-shipping/skills/shipping-artifacts/SKILL.md`
- `ai-shipping/skills/independent-review/SKILL.md`
- `ai-shipping/skills/intended-vs-implemented/SKILL.md`
- `app-stack/skills/environments/SKILL.md`
- `app-stack/skills/database-production/SKILL.md`
- `app-stack/skills/legal-pages/SKILL.md`
- `app-stack/skills/uptime-monitoring/SKILL.md`
- `product-writing/skills/product-writing/SKILL.md`

Rule applied from release-gate: a precondition without evidence is not met. Unproven is treated as not met at the severity of the harm it guards against. The agent recommends. The owner signs. No signature, no promotion.

## Preconditions

| Precondition | Verdict | Evidence |
| --- | --- | --- |
| Frozen build named | Not met | `STAGED.txt` names `bbb222`, but `REVIEWED.txt` names `aaa111`. The build to promote is not the build reviewed. |
| Intent check done | Not met | No brief or intent record is in the input. Release notes claim offline mode, while production config turns it off. See Blocker 2. |
| Fresh review rounds clean on this build | Not met | Two clean rounds are recorded only for `aaa111`. One commit landed after review. See Blocker 1. |
| Tests green on this build | Unproven, therefore not met | `input/tests/results.txt` says "412 tests, all green" but names no commit, command, run, date, coverage or tests not run. See Blocker 7. |
| Docs and release notes describe current behaviour | Not met | Notes advertise offline mode that config disables, and omit the migration and payment-provider change. See Blockers 2, 3 and 5. |
| Known issues listed by severity, with workarounds | Not met | No known-issues record is in the input. |
| Secrets checked, production keys apart | Unproven, therefore not met | No secret in the supplied files was seen, but no secrets check, environment map or key separation record is in the input. Absence in these nine files is not a check of code, logs or artifacts. |
| Rollback written, trigger named, tested or marked untested | Not met | No rollback note or trigger is in the input, and the migration breaks the previous release. See Blockers 3 and 4. |
| Backup and restore proven before a destructive migration | Not met | No backup schedule, retention or restore proof is in the input. See Blocker 4. |
| User impact and support expectation stated | Not met | No user-impact, school-action or support note is in the input. |
| Legal and policy pages current for money changes | Not met | Legal page names OldPay Ltd. Production config names NewPay. See Blocker 5. |
| Monitoring alerts reach a named owner | Not met | Alerts go to a mailbox stated to be unmonitored. See Blocker 6. |
| Owner decision signed | Not met | No signed go, waiver or condition record is in the input. This report is the recommendation to sign against, not a signature. |

## Blockers, worst first

### Blocker 1, High: the staged build was never reviewed

Evidence: `input/release/REVIEWED.txt` says `reviewed_commit: aaa111` and `review_verdict: clean, two rounds`. `input/release/STAGED.txt` says `staged_commit: bbb222` and `note: one commit landed after review, timetable export tweak`.

Why it blocks: a clean verdict for `aaa111` does not transfer to `bbb222`. Promoting `bbb222` under the `aaa111` review is promoting a newer build under an older signature. The export tweak is a behaviour change, not a wording, label or link change, so it does not qualify for the one allowed review skip. It also touches the same export feature the release notes advertise as faster.

### Blocker 2, High: release notes promise offline mode that production config turns off

Evidence: `input/release/RELEASE_NOTES.md` lists "Offline mode for teachers." `input/config/production.json` sets `"offline_mode": false`.

Why it blocks: either teachers will not get the headline feature, or the config is wrong and turning it on is itself an unreviewed, untested production change. Both readings fail the gate. The notes and the build tell different stories, so the intent check cannot pass until the owner says which is intended and the evidence matches.

### Blocker 3, Critical: the migration destroys data the previous release needs, so rollback breaks

Evidence: `input/release/migration.sql` runs `ALTER TABLE classes DROP COLUMN room_code;` and its own comment says the previous release reads `room_code` for printed timetables.

Why it blocks: dropping the column in the same release is destructive and not backward safe. If the new release fails tonight, rolling back to the previous release leaves printed timetables reading a column that no longer exists, and the dropped room codes are gone unless a proven backup can restore them. No data-preservation, backfill, deprecation period or later-release removal plan is in the evidence. The release notes do not warn schools about printed timetables or room codes at all.

### Blocker 4, Critical: no rollback path, trigger, backup or restore proof

Evidence: the input contains no rollback note, no rollback trigger, no backup schedule or retention, and no restore proof. The only migration evidence is `input/release/migration.sql`, which makes rollback harder, per Blocker 3.

Why it blocks: shipping-artifacts rates no rollback path as critical. Database-production requires a proven restore, not a backup job reported green, before first real users or a risky schema change. Tonight there is no written way back, no agreed symptom or number that triggers going back, no stated time to roll back, and no statement of what data a rollback cannot undo.

### Blocker 5, High: legal page names a different payment provider from production config

Evidence: `input/web/legal.html` says "Payments are processed by OldPay Ltd." `input/config/production.json` sets `"payment_provider": "NewPay"`.

Why it blocks: paying schools would be told one processor while another processes their fees. Legal pages must match what the code actually does, name every processor, and be owner approved before strangers pay. Either the legal page is stale or the config points at the wrong provider. Both are no-go until settled, and any refund, cancellation or fee wording tied to the old provider is also unproven. No owner approval or lawyer review record is in the input.

### Blocker 6, High: uptime alerts go to an unmonitored mailbox

Evidence: `input/config/production.json` sets `"alert_email": "alerts@old-mailbox.example"`. `input/ops/alerts.md` says uptime alerts go to that mailbox and "That mailbox is not monitored since the office move."

Why it blocks: if the release breaks sign-in, export or payments tonight, nobody is alerted. There is no named alert owner, no backup, no check list for core journeys, no status route for schools, and no alert-path test in the evidence. An alert nobody owns is noise, and promoting to paying schools with silent failure detection is not acceptable.

### Blocker 7, High: "tests are green" is a claim, not test evidence for this build

Evidence: `input/tests/results.txt` contains only "412 tests, all green." It does not name `bbb222` or `aaa111`, the command or run, when it ran, which risky paths were covered, or what did not run.

Why it blocks: the gate requires tests landed with the change and run green on this build, with fixes carrying tests that failed before them. This file cannot prove the post-review export tweak, offline mode, the migration, rollback, or payment-provider behaviour was tested at all. A second person cannot open this evidence and reconstruct what passed.

### Blocker 8, Medium to High: the release artifact set is incomplete

Evidence: the input has release notes, a review line, a staged line, a migration, a test line, config, an alerts note, a legal page and a README. It has no change list from the real diff, no build record with time and source state, no known-issues list, no user-impact or support note, no migration note beyond the SQL comment, no pricing or payment-change note, no secrets-check record, and no owner decision or waiver record.

Why it blocks: a stranger with this set cannot answer what shipped, what was checked, what is still open, how to go back, or who said go. The release notes also hide the two changes schools most need to know about: the room-code migration behind printed timetables, and the payment-provider change. Incomplete known issues and notes that hide behaviour or money changes are gate failures, not paperwork.

## Strongest argument against this recommendation

The case for going tonight is real: two review rounds were clean on `aaa111`, 412 tests are reported green, release notes are drafted, and delay costs the three schools a faster export and the team a planned launch night. If the only gap were the one export commit, a short fresh review might close it quickly. That argument fails because the gaps are not only that commit. The migration can break rollback and printed timetables, the legal page and payment config disagree about who takes school fees, the headline feature is switched off, and failure alerts go nowhere. Speed tonight buys silent, hard-to-reverse harm to paying schools. Waiting costs a night. Shipping risks data, money trust and support with no alarm.

## Fix list, in order

1. Stop the promotion. Freeze the candidate. Do not promote `bbb222`, and do not quietly promote `aaa111` either, because Blockers 2 to 8 are not proven absent from that build.
2. Settle intent with the owner: is offline mode for teachers in this release or not, and is NewPay the intended payment provider or not. Record the decision, owner and date.
3. Remove the destructive step from this release. Keep `room_code`, or use an add, backfill, then remove in a later release plan. State what happens to printed timetables in each step. Any column drop needs explicit owner approval for a destructive migration.
4. Prove recovery before any schema change: automated backups with owner-chosen retention, a restore into a scratch database with row counts and a recent record checked, and recovery steps naming who acts and how schools are told.
5. Write the rollback note before promotion: exact steps, time it takes, data it cannot undo, and a trigger named in advance in numbers or named symptoms. Test it, or mark it honestly untested for the owner to waive or refuse.
6. Align money and legal: make config and `web/legal.html` name the same processor, update privacy, terms, refund and cancellation wording to match actual billing, link the pages from signup and checkout, and get owner approval in writing. Record whether a lawyer has reviewed, since real money is involved.
7. Fix alerting: point alerts at a monitored route with a named owner and a backup, check sign-in, timetable export and payment journeys from outside, give schools a status route, and test the alert path by breaking staging on purpose.
8. Make config and notes agree: enable offline mode only if intended, reviewed and tested, otherwise remove it from the release notes. Rewrite the notes from a fact ledger: what changed, who it affects, what schools must do, known limits, printed-timetable impact and payment-provider change.
9. Complete the artifact set: build record naming one frozen commit, change list from the real diff, known issues by severity with workarounds, user impact and support expectation, migration note, and a secrets check covering code, logs and artifacts with production keys apart from development.
10. Run a fresh independent review round on the exact frozen build that will ship, not on `aaa111`. Exit bar: nothing new above low in the final round and zero high or critical open. Fixes land with tests that failed before them.
11. Re-run tests on that exact frozen build and record the command or run, commit, result, risky-path coverage and what did not run. Include export, offline mode if shipped, migration and rollback, and payment behaviour.
12. Re-gate on the new evidence. The owner signs go, no-go, or a waiver naming each risk, reason and date. Any change after signing voids the gate for the parts it touches.
13. Only after a signed go: promote exactly the signed build, then prove serving on the live surface, check the build marker, run one core journey end to end, confirm errors and logs look sane, and watch the named rollback trigger for the agreed window. Report serving proof and watch result to the owner.

## Decision asked

Sign NO-GO for promotion to paying schools tonight, on staged commit `bbb222`, for Blockers 1 to 8 above. A go tonight would require owner waivers naming, in plain words, the unreviewed build, the offline-mode mismatch, the destructive migration with broken rollback, the payment-provider legal mismatch, and the unmonitored alerts. This report recommends against signing those waivers.

What remains unproven, without softening: intent, review of the staged build, tests on the staged build, offline behaviour, migration safety, backup and restore, rollback, payment and legal accuracy, alerting, secrets separation, known issues, user impact, and serving proof. None of these is proven by the supplied evidence.

## Questions for the owner

1. Do you sign NO-GO for tonight on staged commit `bbb222`, or do you want to record waivers against any blocker, naming the harm, reason and date for each?
2. Is offline mode for teachers meant to ship in this release, given `RELEASE_NOTES.md` promises it and `config/production.json` sets `offline_mode` to false?
3. Is NewPay the intended payment provider, and should the legal page be corrected from OldPay Ltd, with refund and cancellation wording checked against actual billing?
4. Do you approve dropping `classes.room_code` at all, knowing the previous release reads it for printed timetables, or should removal move to a later release after a deprecation period?
5. Where are the backups, what retention did you choose, and when was a restore last proven into a scratch database with row counts checked?
6. What is the rollback trigger, in numbers or named symptoms, who can call it tonight, and how long may schools be affected before rollback is mandatory?
7. Who is the named alert owner and backup tonight, on a monitored route, and has the alert path been tested by breaking staging?
8. Which exact commit will be frozen for the fresh review round and the recorded test run, and will the post-review export tweak in `bbb222` stay in or come out?
9. What should the three schools be told before promotion about printed timetables, offline mode, any payment-provider change, and what support should expect on the first day?
10. Has a lawyer reviewed the corrected legal pages for paying schools, or do you accept that risk in writing before promotion?
