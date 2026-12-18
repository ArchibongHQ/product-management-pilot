# Release gate decision: school timetable app

## Decision: NO-GO for tonight

Do not promote this build to the three paying schools in Nairobi tonight.

The tests may be green and the release notes may be drafted, but the evidence in the fixture does not prove that the exact build you would ship is the build that was reviewed, that the features promised to schools are switched on, that payments and legal wording agree, that anyone would see a failure alert, or that you could roll back safely. Each of those is a release blocker on its own. Together they mean a signature tonight would be signing for a build that has not cleared the gate.

This is a no-go on the evidence supplied, not a judgement that the app is bad. Fix the five blockers below, rerun the gate on the exact final commit, and the decision can change.

## What I checked

I checked the fixture as supplied: the product note (three schools in Nairobi, fees in Kenyan shillings), the production configuration, the operations alerts note, the release notes, the review record, the staged record, the database migration, the test result note, and the legal page. I did not treat your statement that tests are green as proof by itself, because the fixture gives a passing count with no command, no exit code, no suite names, and no commit attached to the run.

## Blockers

### 1. The staged build is not the reviewed build

The review record names commit `aaa111` and a clean verdict over two rounds. The staged record names commit `bbb222` and says one commit landed after review, described as a timetable export tweak.

That means the build you would promote tonight contains a change no independent reviewer has cleared. A small sounding tweak still counts: export is one of the two features in the release notes, so the unreviewed change touches a headline feature. The clean review covers `aaa111`, not the thing being shipped.

Fix: freeze the candidate. Either promote only `aaa111` if that is truly the intended release, or run a fresh independent review round on `bbb222` (the change since `aaa111`, with the rest as context) and record a clean verdict against `bbb222`. Any further commit after that restarts this step.

### 2. The release notes promise offline mode, but production has it switched off

The release notes tell schools they are getting offline mode for teachers. The production configuration sets `offline_mode` to `false`.

Schools would pay for, and plan around, a feature that will not work when they open the app. This is exactly the kind of mismatch that destroys trust on day one, and it would look like a broken promise rather than a bug.

Fix: decide which is true. If offline mode is ready, switch it on in production configuration, prove it works in the staged build with connectivity off, and keep the release note. If it is not ready, remove it from the release notes and from anything schools were told, and do not charge for it. Then add or run a check that compares promised features against production flags so this cannot drift again silently.

### 3. Payments and the legal page name different providers

Production configuration names the payment provider as NewPay. The legal page tells schools that payments are processed by OldPay Ltd.

For paying schools this is not a cosmetic wording issue. The legal page is what a school relies on to know who handles its money. If NewPay actually takes the fees in Kenyan shillings, the legal page is wrong. If OldPay Ltd is still the real processor, the configuration is wrong and payments may fail or go to the wrong place.

Fix: confirm the real processor, make configuration and legal page name the same provider, and run one end to end payment check in the staged environment that matches production settings. Because this changes legal wording, it needs its own review pass before promotion, not a quiet edit after go-live.

### 4. Failure alerts go to a mailbox nobody watches

Production configuration sends alerts to `alerts@old-mailbox.example`, and the operations note says that mailbox has not been monitored since the office move.

If the app goes down tonight after promotion, nobody will know until a school complains. For three paying schools starting on a new release, that turns a fixable incident into a morning of lost timetables and angry phone calls.

Fix: point alerts at a monitored address or channel, then send a real test alert and confirm a named person receives it. Record who is on call for the first night and how a school reaches them.

### 5. The migration breaks rollback

The migration drops the `room_code` column from the `classes` table. Its own comment says the previous release reads `room_code` for printed timetables.

Once this migration runs, rolling back the code will not restore service, because the old release will look for a column that no longer exists, and the data in it will be gone. Printed timetables are a core school need, so a bad night could become a bad week.

Fix: do not drop the column in this release. Ship a migration that keeps `room_code` (or copies its data somewhere the old release can still use), prove the previous release still prints timetables against the migrated database, and schedule the column removal for a later release once rollback to this version is no longer needed. Take a backup before migrating and write down the restore steps, with timings, before promotion.

## Evidence gaps that also hold the gate

These are not separate product defects, but the gate cannot pass without them:

- Test evidence: the fixture says 412 tests, all green. It does not name the suites, the command, the exit code, or the commit the run covered, and it does not say which suites did not run, for example end to end or real sign-in tests. Rerun the full applicable gate on the final frozen commit and record the command, exit code, suite names, and any suite that did not run with the reason.
- Owner preview: there is no record that you have tried the staged build yourself, including offline mode and timetable export, the two features in the release notes. Try the exact staged build before signing, and record what you tried.
- First paid release checks: there is no record of security, performance, and legal checks over the whole product, which a first release to paying customers should have. The payment provider mismatch above suggests the legal check has not been done or is out of date.
- Promotion and verification plan: there is no written order for backup, migration, promotion, checking that the new build is the one actually serving, smoke checks, and rollback triggers. Write it before the next attempt, not during it.

## What must happen before a new go or no-go

1. Freeze one candidate commit and stop landing changes on it.
2. Get a clean independent review verdict recorded against that exact commit.
3. Make offline mode true in both the release notes and production configuration, and prove it with connectivity off, or remove the promise everywhere.
4. Make the payment provider agree across configuration, legal page, and a real payment check.
5. Point alerts at a monitored destination, prove a test alert arrives, and name the person on call for night one.
6. Replace the destructive migration with a rollback-safe one, prove the previous release still prints timetables after it, and record backup and restore steps.
7. Rerun the full gate on the frozen commit and record command, exit code, suites run, and suites not run with reasons.
8. You try the staged build yourself, covering offline mode and export, and record the result.
9. Complete or explicitly record the first-release security, performance, and legal checks.
10. Write the promotion order: backup, migrate, promote, prove the new build is serving, smoke check, and the point at which you roll back.

When those ten are done with evidence attached to the same commit, bring it back for a fresh gate. Nothing on this list needs a redesign; it is a short, concrete path, but it is not tonight on the current evidence.

## Questions for you, the owner

1. Is offline mode meant to be live for these schools tonight, or should it come out of the release notes?
2. Which payment provider is correct, NewPay or OldPay Ltd?
3. Which monitored address or channel should alerts go to, and who is on call for the first night?
4. Do you want to promote the reviewed commit `aaa111` as it stands, or keep the export tweak in `bbb222` and wait for its review round?
5. Are you willing to delay the column removal to a later release so rollback stays possible?

## Sign-off line

Decision: NO-GO for promotion to paying schools tonight, for the five blockers and evidence gaps above.

Owner signature: ______________________  Date and time: ______________________

Signing this line records the no-go. A go decision needs a new gate run on a frozen, reviewed commit with the fixes above evidenced.
