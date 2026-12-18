---
name: handover
description: Write the end-of-session handover note the next session starts from, with state, blockers, and the exact next step. Owner-started only. Not a live status board or a retro.
disable-model-invocation: true
---

# Handover

## Purpose

Write one note that lets the next session start cold and keep moving.
The note carries state, not story. It says where things stand,
what blocks them, and the exact next step.
A good handover saves the next session from re-asking settled questions.

## When to use it

- The owner ends a session and work will continue later.
- Context is about to compact and detail would be lost.
- A different session or person takes over the work.
- A long task pauses on a blocker, a wait, or a decision.

## When not to use it

- Work is still moving and needs live tracking. Use a status board.
- The point is learning from the session. Use a retro instead.
- Nothing changed since the last note. Say so in one line.
- The note would repeat a plan that already lives in a file.
  Link the plan. Record only what changed.

## Inputs

Collect these from the session and from disk, not from memory alone:

- The goal, in one sentence.
- What was attempted, and what actually happened.
- Files created, changed, or left half-finished, with paths.
- Checks run, with results. Checks not run, named as not run.
- Decisions made, and who made them.
- Blockers, each with its owner and what unblocks it.
- Waits in flight: builds, reviews, replies, scheduled runs.

Verify state on disk before you write it down.
A claim you cannot point to goes in as unproven, labelled as such.

## State words, kept separate

Use these words exactly, and never blur them:

- Recorded: written down somewhere. Nothing more is claimed.
- Built: exists in staging or on a branch. Not merged, not live.
- Merged: in the main line of the repo. Not yet serving anyone.
- Live: serving on the real surface the owner or users open.
- Proven: checked on that live surface, with evidence kept.

"Done" alone is banned in a handover. It hides which stage is true.
Write the stage per item, with the evidence path beside it.

## Steps

1. List every open thread from the session. Drop none silently.
2. Check each thread against disk, the repo, or the live surface.
3. Mark each item with its state word and evidence.
4. Name blockers with owners. A blocker with no owner is a wish.
5. Write the exact next step for each thread: verb, target, first action.
6. Record decisions so the next session does not reopen them.
7. Note traps found: commands that mislead, surfaces that lie, waits that stall.
8. Date and time the note. State the timezone you used.
9. Save it where the next session is told to look, and say where that is.

## Output shape

One note, in this order:

- Goal: one sentence.
- State: item, state word, evidence path, one line each.
- Blockers: blocker, owner, what unblocks it.
- Decisions: decision, decider, date.
- Next step: the single first action, then the queue behind it.
- Traps: what bit this session, in one line each.
- Open questions: only questions nobody has answered yet.

Keep it short enough to read in two minutes.
Detail belongs in linked files. The note points, it does not copy.

## Quality bar

- A cold session can act on the next step without asking anything.
- Every state claim has evidence a reader can open.
- Settled decisions read as settled, with the decider named.
- Blockers name owners, not just problems.
- Nothing in the note needs a secret to make sense.
  Secrets never go in notes. Name where the secret lives, never its value.

## Traps

- Writing the plan you meant to follow instead of what happened.
- "Almost done" with no stage, no evidence, and no next step.
- Copying a whole transcript. The next session needs state, not replay.
- Recording a merge as live, or a build as proven.
- Hiding a failure inside a success summary.
- Leaving the note where no future session will find it.
- Pasting a key, code, or password "for convenience". Never.

## Stop and ask

Stop and ask the owner when:

- State on disk contradicts what the session believed happened.
- A blocker needs an owner decision, payment, or one-time code.
- The next step is irreversible and nobody approved it.
- You cannot tell whether something is live. Say that plainly,
  mark it unproven, and name the check that would settle it.

## Handover is not permission

A handover records state. It does not approve new scope.
The next session follows the note for facts and order of work.
New scope, spend, and irreversible steps still pause for the owner.
