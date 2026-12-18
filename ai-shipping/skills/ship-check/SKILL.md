---
name: ship-check
description: Run the full pre-release check in order when the owner asks to ship, release, or check readiness. Manual only. Never start it on your own.
disable-model-invocation: true
---

# Ship check

## Purpose

Run one ordered check before a release. End with a short report the
owner can sign or refuse. This skill coordinates the other checks in
this pack. It does not replace them, and it does not do their work
by assertion.

## When to use it

- The owner asks, in plain words, to ship or release.
- The owner asks whether a build is ready for real users.
- A release is near and no single record says what was checked.

## When not to use it

- Mid-build, when the change is still moving. Finish the change first.
- For one narrow question. Use the single matching skill instead.
- To bless work nobody reviewed. This check exposes that gap. It
  does not close it by running.

## Inputs you need first

- The brief or intent for this release, in writing.
- The exact build or commit under check. Name it. A moving target
  cannot pass a check.
- What changed since the last release, in plain words.
- Test results from a run you can point to, not a memory of one.
- Known open defects, with severity, or a statement that none is known.
- Where the build will serve, and how promotion and rollback work.

If an input is missing, say which one. Do the parts that do not need
it. Mark the rest as not checked. Never fill a gap with a guess.

## Steps, in order

1. Freeze the target. Record the build identifier and the time.
   Any later change restarts the check for the parts it touches.
2. Compare intent and build. Run intended-vs-implemented. List every
   gap as a finding, not as a footnote.
3. Confirm tests and docs landed with the change. A test promised
   for later is a finding. A doc that describes the old behaviour
   is a finding.
4. Confirm every fix in this release carries a test that failed
   before the fix. Ask for the failing run, not only the passing one.
5. Run code-review on the change and static-audit on the touched
   surface. Record findings by severity.
6. Run independent-review. The reviewer must be fresh: it never saw
   the build, and it is not the session that built the change.
7. Repeat review rounds until a round finds nothing new above low
   severity and no high or critical finding remains open.
8. Check secrets handling. No secret in chat, in the repo, or in
   logs. Production keys apart from development. A key found in
   the wrong place is a critical finding, and rotation is the fix.
9. Gather the release records with shipping-artifacts.
10. Put the evidence in front of the owner through release-gate.
    The owner signs go or no-go. You do not sign for the owner.
11. After a go and promotion, prove the serving build is the
    reviewed build. Check a version marker or build identifier on
    the live surface. A deploy log alone is not that proof.

## The one allowed skip

Only a wording, label or link change may skip a review round. The
owner must agree to the skip in plain words, for that change. Record
the change, the agreement and the date. Any doubt about whether a
change is wording only means it is not. Run the round.

## Severity scale

- Critical: users can lose data, money or access, or a secret is out.
- High: a core journey breaks, or a wrong result reaches users.
- Medium: a real defect with a workaround, or a missing guard.
- Low: cosmetic faults, unclear wording, small friction.
- Note: an observation worth recording, with no action needed now.

## Output shape

- Verdict first: ready to sign, not ready, or ready with named risks.
- The build checked, and the time the check ran.
- One line per step: done with evidence, failed, or not checked.
- Findings by severity, each with where it is and what to do.
- Skips taken, with the owner agreement for each.
- What still needs a live check after promotion.
- The exact decision asked of the owner.

## Quality bar

Every line of the report points at evidence a second person could
open: a run, a record, a screen, a build identifier. If you cannot
point at it, write not checked. A short honest report beats a long
confident one.

## Traps

- Checking a build, then shipping a newer one under the same report.
- Counting the builder self-review as the fresh round.
- Treating a green test suite as proof the right thing was built.
- Letting a deadline lower a severity. Deadlines change scope or
  date. They do not change what a defect does to users.
- Reporting sent, deployed or live when only merged is true.

## Stop and ask the owner

Stop before any one-time code, payment, or irreversible step. Stop
if a secret appears where it should not be. Stop if the only way
forward is weakening a test or a gate. Ask, with options and a
recommendation, and wait for the answer.
