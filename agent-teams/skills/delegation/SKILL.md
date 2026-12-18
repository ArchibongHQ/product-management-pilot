---
name: delegation
description: Delegate a named slice to another agent session or second agent family as peer, builder, or reviewer, with a cold-start brief and separated roles. Not for session handover notes or status boards.
---

# Delegation

## Purpose

Hand a piece of work to another agent session so it can start cold,
do one clear job, and report back in a shape you can check.
One session coordinates. Another builds. A third reviews.
No session reviews its own work.

## When to use it

- The work splits into parts that do not share writable files.
- A fresh reviewer must check work without seeing how it was built.
- A second agent family should act as peer, builder, or reviewer.
- One session is stuck and a different approach may break the loop.
- Parallel work saves real time and the parts cannot collide.

## When not to use it

- The task is small enough that a brief costs more than the work.
- The parts share one file, one database, or one live surface.
- The next step is an owner decision, not execution.
- You only need a note for the next session. Use handover instead.
- You only need live status. Use a status board instead.

## What never delegates

Keep these with the owner, every time, without exception:

- Owner decisions: scope, price, naming, launch, and trade-offs.
- Secrets: keys, passwords, tokens, and one-time codes.
- Payments, purchases, refunds, and billing changes.
- Irreversible steps: deletes, sends, publishes, and migrations.
- Final sign-off that work is done, live, or fit to release.
- Any step the owner said to pause on.

A delegate that hits one of these stops and reports. It does not
work around the pause, guess a value, or ask a third party.

## Inputs

Gather these before you write the brief:

- The goal in one sentence, and why it matters.
- The exact slice: files, folders, or surfaces owned by this delegate.
- What is out of scope, named plainly.
- Decisions already made, so the delegate does not reopen them.
- Source material the delegate may read, with paths.
- The verification step expected on return.
- The time or token budget, if one applies.

If an input is missing and it changes the work, ask the owner first.
Do not fill the gap with a plausible guess.

## The brief shape

Write the brief so a cold session needs nothing else:

1. Goal: one sentence, plus what done looks like.
2. Ownership: the slice, and the staging area for its files.
3. Context: decisions in force, with dates where they matter.
4. Constraints: rules that bind this slice, stated, not linked only.
5. Steps: the order of work, or freedom to choose, said either way.
6. Verification: commands to run, checks to pass, evidence to return.
7. Report shape: files changed, results, gaps, and open questions.
8. Stop rules: what pauses for the owner, named in the brief itself.

Name skills or tools the delegate must use, with paths.
Name what it must not open, run, or change.

## Steps

1. Split the work into slices with no shared writable resource.
2. Give each slice one owner session and one staging area.
3. Write one brief per slice, using the shape above.
4. State the role: peer for ideas, builder for making, reviewer for checking.
5. For review, give the reviewer the artifact and the bar, not the build story.
6. Start delegates only when their inputs are ready.
7. Collect reports in the agreed shape. Check evidence, not claims.
8. Merge results yourself. Resolve conflicts at the coordinator level.
9. Report to the owner: done, running, pending, and blocked, with reasons.

## Second agent family

A different agent family is useful in three roles:

- Peer: challenge the plan before building starts.
- Builder: own one slice, in its own staging area, under the same brief rules.
- Reviewer: check the finished artifact cold, against a written bar.

Give the second family the same brief quality as any delegate.
Read its output as evidence to check, never as work already verified.
If no second family can run, fail loudly: say so in the report,
name what check is missing, and do not silently skip the review.
A skipped check reported as done is worse than no check at all.

## Output shape

Each delegate returns:

- What it did, in plain words, against the brief goal.
- Files created or changed, with paths.
- Verification run, with the actual result, not a summary claim.
- Gaps: what it could not do, check, or confirm.
- Decisions it needs from the owner, if any.
- Skills or tools used, changed, or skipped, with the risk.

The coordinator returns one combined report to the owner.
It keeps recorded, built, merged, live, and proven separate.

## Quality bar

- A cold reader could start from the brief alone.
- No two delegates can write the same file at the same time.
- Reviewer and builder are different sessions, always.
- Every claim in a report points to evidence you can open.
- Owner-only steps are named in the brief, not discovered mid-run.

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

## Traps

- Briefing by reference: "see the earlier chat" helps nobody cold.
- Shared staging: two builders, one folder, silent overwrites.
- Reviewer briefed with the builder's reasoning, so it agrees by design.
- Delegating the decision and keeping only the typing.
- Fan-out past what the machine or the budget can carry.
- Accepting "done" with no verification output attached.
- Secrets pasted into a brief so a delegate can "just run it".
  Secrets never go in chat, briefs, or files. Use secure storage.

## Stop and ask

Stop and ask the owner when:

- The slice needs a secret, a payment, or a one-time code.
- The work turns irreversible, or wider than the brief.
- Two delegates disagree on a fact that changes the result.
- No reviewer can run and the check was a gate, not a nicety.
- The brief cannot be written without inventing an input.
