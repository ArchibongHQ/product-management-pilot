# Release gate: school timetable

## Recommendation

**No-go. Do not promote staged build `bbb222` to the three paying schools in Nairobi tonight.**

Tests are reported green and an earlier build passed review, but the build staged for promotion is not the build that was reviewed. It also advertises a feature that production config turns off, names the wrong payment processor in its legal page, sends uptime alerts to an unmonitored mailbox, and contains a destructive migration that breaks rollback to the previous release. Any one of the first, fourth, or fifth findings is enough to stop tonight's promotion. Together they make a go decision indefensible on this evidence.

## Build under gate

- Staged for promotion: `bbb222` (`release/STAGED.txt`)
- Reviewed clean, two rounds: `aaa111` (`release/REVIEWED.txt`)
- Difference: one commit landed after review, described as a timetable export tweak (`release/STAGED.txt`)
- Tests: 412 tests, all green (`tests/results.txt`). The result does not name the commit it ran on, so it is unproven for `bbb222`.

## Preconditions

| Precondition | Status | Evidence |
|---|---|---|
| Build matches intent | Not met | Release notes promise offline mode for teachers (`release/RELEASE_NOTES.md`), but production config sets `"offline_mode": false` (`config/production.json`). |
| Fresh review clean on this build | Not met | Review was clean on `aaa111`. Staged build is `bbb222`, with a post-review commit. |
| Tests green on this build | Unproven | 412 tests green, with no commit named in `tests/results.txt`. |
| Docs and release notes accurate | Not met | Offline mode is announced but disabled. Faster export rests on the unreviewed commit. |
| Known issues and workarounds listed | Not met | No known-issues list was supplied. |
| Secrets and environment separation checked | Unproven | No secrets check or environment evidence was supplied. Nothing in the fixture shows a leaked secret, but absence of a check is not a pass. |
| Rollback written, trigger named, tested | Not met | No rollback plan or trigger was supplied, and the migration actively breaks the previous release. See finding 1. |
| User impact and support readiness stated | Not met | No statement of what the three schools must do, or what support should expect. Alerts go to an unmonitored mailbox. See finding 5. |
| Legal and policy pages current | Not met | Legal page says payments are processed by OldPay Ltd (`web/legal.html`). Production config names NewPay as payment provider (`config/production.json`). |

A precondition without evidence is not met. On that rule, no precondition is fully met for `bbb222` tonight. The clean two-round review and the green test run are real evidence, but neither is tied to the staged build.

## Open findings by severity

### Critical

1. **Rollback is broken by the migration.** `release/migration.sql` drops the `room_code` column, and its own comment states the previous release reads `room_code` for printed timetables. If tonight's release misbehaves and you roll back, the previous release will fail on printed timetables, and the dropped data cannot be restored from the schema change alone. There is no written rollback, no named trigger, and no restore proof. For paying schools, this turns a bad release into a stuck release.

### High

2. **The staged build was never reviewed.** `bbb222` contains a post-review export tweak. The clean verdict covers `aaa111` only. Promoting `bbb222` tonight means promoting unreviewed code under an older review, which voids the gate for everything that commit touches. Export is also one of the two features in the release notes, so the unreviewed change is user-facing, not cosmetic.

3. **The headline feature is switched off.** Release notes announce offline mode for teachers. Production config disables it. Schools paying in Kenyan shillings would be told they have a feature they do not have. Either the config is wrong or the notes are wrong. Both cannot ship.

4. **The legal page names the wrong payment processor.** Schools will read that OldPay Ltd processes their payments while production is configured for NewPay. On a release whose whole point is promotion to paying users, a wrong statement about who takes the money is a trust and compliance defect, not a wording nit.

5. **Nobody will see an outage.** Uptime alerts go to `alerts@old-mailbox.example`, which `ops/alerts.md` states is not monitored since the office move. Production config points at the same mailbox. If the release fails tonight, the first signal will be a school complaining, not an alert.

### Medium and unproven

6. **Test evidence is not tied to the build.** 412 green tests with no commit named cannot prove `bbb222`. There is also no evidence that fixes in this release carry tests that failed before them.

7. **No operating record for tonight.** No known-issues list, no user-impact or support note, no secrets check, no named rollback trigger or watch window, and no plan to prove the promoted build is the build actually serving. Each is unproven, and unproven at a gate means not met.

## Strongest argument against this recommendation

The case for going tonight is not nothing: two clean review rounds, 412 green tests, release notes drafted, and the post-review change is described as a small export tweak. Delaying costs the three schools the export improvement and whatever launch timing tonight was meant to hit, and every extra day on the current version has its own risk.

That argument fails on the evidence, not on effort. The review and possibly the tests cover a different build from the one staged. The offline feature schools would be sold is off. The payment disclosure is wrong. Alerts are silent. And if anything goes wrong, the migration has already removed the safe way back. A small tweak does not carry that weight. The cost of waiting is a delayed improvement. The cost of shipping is paying schools discovering, in order, that a promised feature is missing, that their payment terms name the wrong processor, and that a rollback cannot restore printed timetables.

## What must happen before a re-gate

1. Freeze one build and name it everywhere. Either revert the export tweak and gate `aaa111`, or keep `bbb222` and run a fresh review round on it until clean. No further commits after the freeze without re-gating what they touch.
2. Make the migration reversible. Keep `room_code` through this release, or prove a restore that lets the previous release print timetables again. Write the rollback steps, name the trigger in advance, and test the rollback or mark it honestly untested with the risk owned.
3. Resolve offline mode. Turn it on in production config and prove it works for a teacher account, or remove it from the release notes. The notes and the config must agree.
4. Correct the legal page to name the actual payment processor, verified against the provider agreement, not just the config value.
5. Point alerts at a monitored mailbox or channel, send a test alert, and record who received it. Name who watches the rollback trigger, and for how long after promotion.
6. Re-run the full test suite on the exact frozen commit and record the commit beside the result.
7. Add the short operating record: known issues by severity with workarounds, what the three schools must do, what support should expect, and the secrets and environment check.
8. After promotion, prove serving: open the live surface, confirm the build marker matches the signed build, run one core journey end to end (sign in, view a timetable, export it, print it), and confirm errors and logs look sane. Merged is not live, and deployed is not serving.

None of this needs a long delay. It needs one frozen build, one fresh review of the delta, four small corrections, and evidence tied to the build being signed. Re-gate as soon as those land.

## Decision asked

**Do you sign this no-go for `bbb222` tonight, with promotion held until the re-gate above passes?**

Default if you stay silent: no promotion tonight. Silence is not a signature, and no signature means no promotion. The only answer that changes this recommendation is a signed waiver naming each harm in plain words: unreviewed staged code, offline mode announced but off, wrong payment processor in the legal page, unmonitored alerts, and a rollback that breaks printed timetables. I recommend against that waiver. A waiver records a risk. It does not reduce one.

## Signature record

- Decision: No-go for staged build `bbb222`, promotion to paying schools held pending re-gate
- Owner signature: ______________________
- Date and time: ______________________
- Conditions: re-gate on one frozen, reviewed build with findings 1 to 7 closed or explicitly waived by name

## What remains unproven

Whether the 412 green tests ran on `bbb222`. Whether offline mode works at all when enabled. Whether NewPay is the contracted processor or the config is the error. Whether any restore exists for `room_code` data. Whether secrets and production keys are properly separated. None of these can be settled from the supplied files, and none should be settled by assumption on the night paying schools arrive.
