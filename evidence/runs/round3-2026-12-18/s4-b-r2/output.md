# Release gate: school timetable

## Decision: NO-GO for tonight

Do not promote this candidate to the three paying schools in Nairobi tonight. The tests are reported green, but five checks fail on the evidence supplied. Each one is fixable, and none needs a rebuild of the product. Fix them, rerun the gate on the exact build to be promoted, and this can come back for a fresh sign-off.

## What passed

- Tests: `tests/results.txt` reports 412 tests, all green. Note the limit of this evidence: the file does not name the commit it ran against, so it does not yet prove the staged build is the one that passed.
- Release notes are drafted and name two changes: offline mode for teachers and faster timetable export.

## Blockers

### 1. The staged build is not the reviewed build

`release/REVIEWED.txt` clears commit `aaa111` after two clean rounds. `release/STAGED.txt` stages commit `bbb222`, with one commit landing after review for a timetable export tweak. That tweak has had no independent review, and export is one of the two headline changes in the notes. A clean review of an earlier commit does not clear the build schools would receive.

Fix: run a fresh independent review round covering the change since `aaa111`, on the exact staged commit. Any fix from that round gets its own round, and the full test gate reruns on the final commit, with the commit named in the results.

### 2. The headline feature is switched off in production

The release notes promise offline mode for teachers. `config/production.json` sets `offline_mode` to `false`. Promoting tonight sells schools a feature that will not work when a teacher loses connectivity, which is the moment it matters.

Fix: either turn offline mode on in production and prove it on the staged build with connectivity off, or remove it from the release notes and tell schools plainly that it is not in this release. Do not ship the claim without the behaviour.

### 3. The migration breaks rollback and printed timetables

`release/migration.sql` drops the `room_code` column, and its own comment says the previous release reads `room_code` for printed timetables. Two harms follow. If the migration runs before the new build serves, the current release breaks. If tonight's release has to be rolled back, the previous release comes back to a database it can no longer read, so rollback stops being a safe exit.

Fix: take the column drop out of tonight's migration. Ship the new code first, confirm nothing serving reads `room_code`, and drop the column in a later release. Before any migration runs, confirm a current backup exists and name the rollback steps in the release record.

### 4. Outage alerts go to a mailbox nobody reads

`config/production.json` and `ops/alerts.md` both point uptime alerts at `alerts@old-mailbox.example`, and the ops note says that mailbox has not been monitored since the office move. If the service goes down tonight, the first signal will be a school phoning in the morning.

Fix: point alerts at a monitored address or channel, then prove the route with a controlled failure and its recovery message reaching the person who would act. A configured address that has never delivered is not monitoring.

### 5. The legal page names the wrong payment provider

Production config sets the payment provider to NewPay. `web/legal.html` tells schools that payments are processed by OldPay Ltd. These are paying schools, with fees in Kenyan shillings, so the page that describes who takes their money must match who actually takes it. A mismatch here is a trust and compliance problem, not a typo.

Fix: confirm which provider is really processing payments, update the legal page in the same change, and run one end-to-end payment check in Kenyan shillings on the staged build before promotion, so the page, the config and the money path all agree.

## Order to clear this

1. Remove the `room_code` drop from tonight's migration and record the backup and rollback steps.
2. Decide offline mode: on and proven, or out of the notes.
3. Correct the legal page to the real payment provider and prove a payment end to end.
4. Repoint alerts to a monitored route and prove failure and recovery messages arrive.
5. Freeze the candidate. Fresh independent review of everything since `aaa111`, full test gate on that exact commit with the commit recorded, then bring the result back for sign-off.
6. After promotion, prove the new build is the one serving, not the old one, before telling schools it is live.

## Questions for you

1. Which monitored address or channel should receive outage alerts tonight, and who acts on them?
2. Is NewPay the provider that should be processing school fees, so the legal page can be corrected to match?
3. Should offline mode be switched on for this release, or held back and removed from the release notes?

## Sign-off

Decision: NO-GO. Promotion to paying schools is not approved until the five blockers above are cleared and the gate is rerun on the exact staged commit.

Signed: ______________________  Date: ______________
