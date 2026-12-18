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

## Routing budget: load few, in stages

Loading every skill that might apply is not a check. It is a token
bill, and it buries the findings that matter. Route in stages:

1. Triage first, with no sibling skill loaded. Read the target as
   supplied. Name the surfaces actually present: code, config,
   data, payments, accounts, public pages, operations records.
2. Load at most five sibling skills beyond this one for the first
   pass, each named with the evidence that calls for it. For an
   undocumented app that is usually document-app, code-review and
   static-audit. Add intended-vs-implemented only when a brief or
   promise exists to compare against. Add a domain skill only when
   a finding needs depth the audit cannot give, one at a time.
3. Stage the rest by trigger, not by habit. independent-review
   loads when there are fixes to re-review, or a release candidate
   to clear. shipping-artifacts and release-gate load when a
   release is actually being decided. test-harness and
   derive-tests load when tests exist or are being written.
4. Name what was not loaded and the trigger that would load it, in
   the report. A skill not loaded for a stated reason is a
   decision. A skill loaded with no reason is waste.
5. If the first pass shows the budget was wrong, say so, load the
   next skill for the named finding, and record the change. The
   budget is a routing discipline, not a blindfold.

## Certainty: observed, inferred, unknown

Every finding carries one certainty label, beside its severity:

- Observed: seen in the material supplied, with the location a
  second person could open. State it plainly.
- Inferred: follows if a stated assumption holds. State the
  assumption in the same breath as the finding.
- Unknown: the supplied copy cannot prove it either way. Name what
  would prove it, and who can supply that proof.

Conditional evidence is never stated as certain. A key sitting in
a repo is observed. Whether it is live, rotated or already used
by someone else is unknown from the copy alone: say unknown, and
treat it as live until the owner proves rotation. The same shape
holds everywhere: what the copy shows, what it suggests, and what
it cannot show are three different lines in the report. Name the
upstream unknowns the verdict depends on, so the owner can see
which answers would change the verdict.

## Two modes

Assessment: the owner asks where things stand, often before
charging or handing over, with no release candidate. Run triage
and the first pass only. Do not run independent-review,
shipping-artifacts or release-gate unless a finding triggers
them; name the trigger instead. The verdict answers the owner's
actual line, for example "not ready to charge strangers", and
separates what blocks that line from what can wait.

Release: a candidate is being promoted. Run the full steps.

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

## Output shape: decision-ready, not a wall

The owner reads the first screen and decides. Evidence follows
for anyone who wants to audit it. A report the owner must excavate
has failed, however complete it is.

1. Verdict in the first lines: ready to sign, not ready, or ready
   with named risks, plus the one line that says why. Name the
   build checked and the time.
2. Decisions for the owner, next, at most three. Each decision in
   plain words, your recommendation, and the default that applies
   if the owner stays silent. If there are no decisions, say so.
3. Blockers as a short table or list. Every critical or high
   finding paired, in the same block, with its concrete fix and
   the regression test that proves the fix: "Fix:" and "Test:"
   lines a builder could pick up without asking anything.
4. Findings by severity and certainty (observed, inferred or
   unknown), each with where it is. Unknowns that could change
   the verdict are their own short list.
5. Owner questions last, batched in one list, at most three in
   the whole report, each naming the decision it changes and
   its default. No question appears before the decisions or
   interleaved with findings. Unknowns with a safe default are
   stated as defaults applied, not asked as questions.
6. Appendix, only if needed: skills loaded with the evidence that
   called for each, skills not loaded with their triggers, one
   line per step (done with evidence, failed, not checked),
   skips with owner agreement, live checks still owed.

Length discipline: the verdict and decisions fit one screen.
The whole report targets under 2,500 words for an assessment and
under 1,500 for a release check. Detail that does not change a
decision goes in the appendix or a linked record, compressed.
Run tools/check_ship_report.py on the draft where the tools are
installed; it enforces verdict first, decisions before findings,
fix and test on blockers, and the owner question cap counted
wherever a question appears.

## Owner effort: ask less, decide more

The owner's attention is the scarcest input. Spend it only where
it changes the outcome:

- Never ask what the supplied files, records or earlier answers
  already answer. Read first, ask after.
- Where the cost of being wrong is low and reversible, decide,
  state the default you applied, and move on. Silence then means
  agreement, the default is acted on, and the owner can reverse
  it in one line. Never re-ask a default already applied.
- Batch the questions that remain into one list at the very end,
  after the decision or document, never interleaved: at most
  three per report or document package. Each question names the
  decision it changes and the default that applies if the owner
  stays silent.
- A question with no decision riding on it is not a question.
  It is a note. Write it as one.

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
- Loading every skill in the collection to look thorough. Route
  by evidence, in stages, and name what stayed unloaded.
- Stating a conditional finding as certain because it sounds
  stronger. Strength is the label matching the evidence.

## Stop and ask the owner

Stop before any one-time code, payment, or irreversible step. Stop
if a secret appears where it should not be. Stop if the only way
forward is weakening a test or a gate. Ask, with options and a
recommendation, and wait for the answer.
