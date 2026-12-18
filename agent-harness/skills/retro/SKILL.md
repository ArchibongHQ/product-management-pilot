---
name: retro
description: Turn one session's learnings into setup changes, with evidence, one change at a time, then verify. Owner-started only. Not a handover note or a live status board.
disable-model-invocation: true
---

# Retro

## Purpose

Turn what a session taught you into a better setup.
A retro ends with a change in the instructions, hooks, skills,
or workflow, and proof the change works.
A retro that ends with only observations changed nothing.

## When to use it

- A session hit friction, failure, or a repeated mistake.
- The owner asks what the setup should learn from recent work.
- The same correction has been given more than once.
- A workaround was used and should become the normal path, or die.

## When not to use it

- Work is mid-flight and needs state saved. Use handover instead.
- The session ran clean and taught nothing new. Say so, briefly.
- The fix is a product decision. That belongs to the owner,
  not to setup tuning.
- You want to rewrite everything at once. That is a redesign,
  and it needs its own plan and approval.

## Inputs

Ground the retro in evidence, not impressions:

- What was attempted, and where it slowed, failed, or surprised.
- Error messages, logs, and outputs, kept as they appeared.
- Corrections the owner gave, in their words where possible.
- Time or tokens spent on avoidable loops.
- The current setup text the learning would change.

If you cannot point to evidence, label the item a hunch.
Hunches get watched. They do not get setup changes yet.

## Steps

1. List candidate learnings from the session, one line each.
2. Attach evidence to each: a log, a correction, a repeated cost.
3. Sort by cost: what wasted the most time or risked the most harm.
4. Pick one change. The highest-cost item with clear evidence wins.
5. State the change as a rule a future session can follow cold.
6. Say where it lives: instruction file, hook, skill, or workflow.
7. Make the change. Keep it small enough to undo in one step.
8. Verify: rerun the failing case, or simulate it, and keep the result.
9. Record what changed, why, and the evidence, with a date.
10. Park the rest as a dated list. Do not batch unproven changes.

## One change at a time

This rule is the core of the skill:

- Two changes at once hide which one helped or hurt.
- A verified small change beats a sweeping rewrite.
- If the change fails verification, revert it and say so.
- The next retro takes the next item from the parked list.

The only exception is a safety fix: a leak, a wrong-identity risk,
or a destructive path gets closed at once, then verified.

## Where changes belong

- A rule every session must follow: the instruction file.
- A rule that must hold even when forgotten: a guardrail hook.
- A method for one kind of task: the skill for that task.
- A sequence of steps with owners: the workflow document.
- A fact about state: the status board or handover, not instructions.

Putting a learning in the wrong place makes it invisible or noisy.
A status fact in the instruction file taxes every future session.

## Output shape

One short record:

- Session: date, goal, one line.
- Learning: what happened, with evidence.
- Change: the exact edit, and where it lives.
- Verification: what you ran, and the result.
- Parked: remaining items, dated, in cost order.
- Reverted: anything tried and undone, with the reason.

## Quality bar

- Every change traces to evidence from a real session.
- The new rule reads clearly to a cold session with no context.
- Verification ran the failing case, not a friendlier one.
- The setup got shorter or clearer, not only longer.
  If a rule replaces an older one, the older one is removed.
- No secret, code, or password appears anywhere in the record.

## Traps

- Retros that praise the session and change nothing.
- Rules written from one odd case that tax every normal case.
- Adding a rule where a hook should enforce it, or the reverse.
- Editing setup mid-task, then forgetting which version ran.
- Treating the owner's one-off preference as a permanent rule
  without asking whether it should stick.
- Recording learnings nobody will ever read again.
  If it matters, it changes the setup. If not, drop it.

## Stop and ask

Stop and ask the owner when:

- The change alters a standing rule the owner set.
- Two learnings pull in opposite directions.
- The fix needs spend, a new tool, or a new account.
- Evidence is thin and the change would be hard to undo.
- The learning points at a product decision, not the setup.

## Closing the loop

A retro is done when the change is in place and verified,
or when the owner decides the learning needs no change.
Report which of those happened. Do not report a list of
observations as if the setup improved.
