# Release gate: school timetable

## Verdict: NO-GO

Do not promote this candidate to the three paying schools in Nairobi tonight. The packet contains six blockers. Green tests do not clear them, because the test result is not tied to the staged build and the other faults sit outside what a passing suite proves.

## Blockers

1. **The staged build is not the reviewed build.** Review cleared commit `aaa111` after two rounds. Staging holds `bbb222`, with a later timetable export change. That change has no review evidence, so the clean verdict does not cover what would ship. Review the exact staged commit, or stage `aaa111` and nothing else.

2. **The gate evidence does not identify its subject.** The packet says 412 tests passed. It does not name the commit tested, the suites included, any suite left out, or the run's exit status. Re-run the full gate on the exact commit proposed for promotion and record those details with the result.

3. **The release notes promise a feature production has switched off.** The notes announce offline mode for teachers, while production configuration sets `offline_mode` to `false`. Schools would be sold a capability they cannot use. Either turn it on and prove it works for a teacher account in production-like conditions, or remove the claim from the notes and every selling surface before release.

4. **The payment provider named to customers disagrees with configuration.** Production configuration names NewPay. The legal page says payments are processed by OldPay Ltd. For schools paying fees in Kenyan shillings, that mismatch is a trust and legal problem, and it may also mean checkout points at a provider the legal text does not cover. Settle which provider is real, make configuration, checkout and legal text agree, and get owner sign-off on the corrected legal wording.

5. **Outage alerts go to a mailbox nobody watches.** Both production configuration and the operations note send uptime alerts to `alerts@old-mailbox.example`, and the note says it has not been monitored since the office move. A failure tonight could run until a school complains. Point alerts at a monitored address and prove delivery with a controlled test alert before promotion.

6. **The migration breaks the way back.** It drops `classes.room_code`, and its own comment says the previous release reads that column for printed timetables. Once applied, rolling back to the previous release would break printed timetables, and any old code still serving during the changeover could fail. Keep the column for this release, move readers off it first, and drop it in a later release once no live or rollback build needs it. If the drop must stay, prepare and rehearse a forward fix that restores the column and its data before anyone signs.

## Also not evidenced in the packet

The packet gives no migration dry-run or ledger state, no rollback rehearsal, no backup restore result, and no record that the owner has tried the changed export and offline flows. These are gaps in evidence rather than proven faults. Close them, or record each one as an explicit owner waiver, before the next gate. A waiver must be labelled as a waiver, not ticked as done.

## What must happen before a new verdict

1. Freeze one candidate commit. Review that exact commit and run the full gate on it, recording suites run, suites omitted and exit status.
2. Resolve the offline mode claim, the payment provider mismatch and the alert address. Prove the alert route with a test message.
3. Rework the migration so the previous release can still run, or rehearse the restore path.
4. Re-present the packet with the missing evidence or named waivers. Only then ask for a signature.

## Decisions only you can make

1. Which payment provider is correct for these schools, NewPay or OldPay Ltd?
2. Should offline mode ship tonight once proven, or should the claim be withdrawn from this release?
3. Which monitored mailbox should receive outage alerts?

## Sign-off

Recommendation: **NO-GO. Do not promote tonight.**

Owner signature: ______________________  Date: ______________
