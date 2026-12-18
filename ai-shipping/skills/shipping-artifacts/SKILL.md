---
name: shipping-artifacts
description: Produce the records a release needs, when preparing a release, a handover, or proof of what shipped, and when the owner asks what the release includes.
---

# Shipping artifacts

## Purpose

Make the small set of records that let a release be checked,
signed, rolled back and explained later. Records written after the
fact from memory are stories. Records written during the release,
from evidence, are proof.

## When to use it

- Preparing a release for the owner gate.
- Handing a build to another person or agent.
- After an incident, to state exactly what was live and when.
- When the owner asks what changed, for whom, at what risk.

## When not to use it

- As busywork for a change that never reaches users. Keep the set
  sized to the risk. A label fix needs a line, not a binder.
- To invent proof. An artifact records evidence. It never creates
  the appearance of checks that did not run.
- Instead of the checks themselves. Paper over an unreviewed
  build is still an unreviewed build.

## The core set

- Release note: what changed, for whom, in plain words.
- Build record: exact build identifier, time, and source state.
- Change list: each change, its intent, and its risk area.
- Test record: what ran, where, with what result, and what did
  not run.
- Review record: rounds, reviewer freshness, findings, fixes.
- Known issues: open defects by severity, with workarounds.
- Rollback note: how to go back, how long it takes, what data
  a rollback cannot undo.
- Owner decision: go or no-go, signed, with date and conditions.

Add only what this release needs beyond the core: a migration note
where data moves, a pricing note where money changes, a comms note
where users must be told something before or after.

## Inputs you need first

- The frozen build identifier and the change list.
- Test and review evidence, as pointers, not summaries alone.
- Open findings with severity and owner.
- Promotion and rollback steps, tested or marked untested.
- Any user-facing wording that ships with this release.

## Steps

1. Freeze the build. Every artifact names the same identifier.
   If the build changes, the set is stale. Say so and redo it.
2. Write the release note for a reader who did not build it.
   Lead with what users get or lose. Name behaviour changes,
   price changes and anything users must do.
3. Build the change list from the real diff and decisions, not
   from the plan. Plans describe hopes. Diffs describe facts.
4. Attach test evidence: command or run, result, and coverage of
   the risky paths. List what did not run in the same breath.
5. Attach the review record: fresh rounds, exit bar result,
   skips with owner agreement, open findings by severity.
6. Write known issues honestly. A known high with a workaround
   and an owner decision can ship. A hidden one cannot.
7. Write rollback before promotion, not during an incident.
   State the trigger for rolling back in advance, in numbers or
   named symptoms, so the call is calm when it comes.
8. Check secrets across the whole set. No key, token, password
   or one-time code in any artifact, screenshot or log excerpt.
   Production details stay out of shared records.
9. Hand the set to release-gate. The gate reads artifacts. It
   does not hunt for evidence across chat history.

## Severity for artifact gaps

- Critical: no build identifier, no rollback path, or a secret
  inside an artifact.
- High: no review record, or test evidence missing for a core
  journey.
- Medium: known issues incomplete, or release note hides a
  behaviour or price change.
- Low: unclear wording a reader can still act on.
- Note: a record that would help later, not needed to sign now.

## Output shape

- The artifact set, each item present, missing or not needed,
  with a reason for not needed.
- Pointers to evidence, never bare claims of done.
- Gaps by severity, worst first.
- One line stating whether the set is ready for the owner gate.

## Quality bar

A stranger with the set, and nothing else, can answer: what shipped,
which build, what was checked, what is still open, how to go back,
and who said go. If any answer needs chat history, the set is not
finished.

## Traps

- Copying last release records and editing the date.
- Writing tests passed with no run a reader can open.
- Listing merged work that is not in this build.
- Hiding a known issue to make the gate easier. The gate exists
  so the owner sees it.
- Screenshots that carry real user data or secrets. Use sample
  data, label it sample, and check every corner of the frame.

## Stop and ask the owner

Stop if an artifact needs a secret, a payment detail or a one-time
code to complete. Stop if rollback is impossible and the owner has
not agreed to that risk in plain words. Stop if records disagree
about which build is shipping. Settle the facts first.
