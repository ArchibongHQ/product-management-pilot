---
name: flight-deck
description: Keep a live status board that survives context compaction, with done, running, pending, blockers, and owners, updated on a set cadence. Not an end-of-session handover or retro.
---

# Flight deck

## Purpose

Keep one status board that always answers: what is done,
what is running, what is pending, what is blocked, and who owns it.
The board lives in a file, not in chat memory.
When context compacts or a session ends, the board survives.

## When to use it

- Work runs across sessions, agents, or days.
- Several threads move at once and collide if untracked.
- The owner asks "where are we" and deserves a checked answer.
- Long waits, builds, or reviews need watching, not forgetting.

## When not to use it

- One short task in one session. A checklist in chat is enough.
- The session is ending. Write a handover note instead,
  and let the board carry the live state behind it.
- The content is learning, not state. That is a retro.
- Nobody will update it. A stale board is worse than none,
  because it gets believed.

## Inputs

- The goal and the threads of work under it.
- Each thread's owner: a session, an agent, or the owner.
- Evidence links: files, runs, checks, surfaces.
- Blockers and waits, with what ends each wait.
- The update cadence the owner expects.

Verify before you write. A board entry copied from chat memory
without checking disk or the live surface is a rumour with formatting.

## Board shape

One board, fixed sections, same order every time:

- Goal: one sentence, plus the date the board was last checked.
- Done: item, state word, evidence. Proven items say how.
- Running: item, owner, started when, next checkpoint.
- Pending: item, owner, what it waits for.
- Blocked: item, blocker, blocker owner, what unblocks it.
- Decisions needed: question, options if known, who decides.
- Next update: when the board will be checked again.

Keep state words honest: recorded, built, merged, live, proven.
An item moves to done only at the stage the goal actually needs,
and the evidence sits beside the claim.

## Update cadence

Agree a cadence and keep it:

- Update on every state change: start, finish, block, unblock.
- Update on a timer during long work, even if nothing moved.
  "No change, still waiting on X" is a real update.
- Update before reporting to the owner. Check first, report second.
- Stamp each update with date, time, and timezone.

Silence reads as stall. A board that updates on cadence
lets the owner stop chasing and start deciding.

## Steps

1. Create the board where every session is told to look.
2. List threads with owners. No owner means not started, say so.
3. Check each thread against disk, runs, or the live surface.
4. Fill the sections. Empty sections say "none", not blank.
5. Name blockers with owners and unblock conditions.
6. Set the next update time and honour it.
7. On each update, move items, restamp, and note what changed.
8. Archive finished boards with the work, dated, when the goal closes.

## Owners and blockers

- Every running or pending item has exactly one owner.
- Shared ownership means nobody owns it. Split or assign.
- A blocker names who can clear it and what they must do.
- Owner-only blockers say so: decision, payment, one-time code,
  secret entry, or final sign-off. These pause, never route around.
- Waits name their end condition: a run finishing, a reply landing,
  a date arriving. A wait with no end condition is a blocker.

## Output shape

The board itself is the output, plus a short report when asked:

- Counts: done, running, pending, blocked.
- What changed since the last update.
- The top blocker and its owner.
- Decisions needed from the owner, if any.
- When the next update lands.

Report from the checked board, never from memory of the board.

## Quality bar

- A cold reader knows the state in under a minute.
- Every done item carries evidence a reader can open.
- No item sits in running with no checkpoint or stale stamp.
- Blockers have owners. Decisions have deciders.
- The board and the live surface agree, checked, not assumed.
- No secrets on the board. Name where a secret lives, never its value.

## Traps

- Updating the board from chat claims without checking surfaces.
- Done lists that grow while the live surface never changes.
- Running items nobody owns, ageing quietly for days.
- Two boards for one goal, drifting apart. One board, one truth.
- Board as diary: long stories, no state. Keep entries one line.
- Deleting blocked items to make the board look clean.

## Stop and ask

Stop and ask the owner when:

- The board and the live surface disagree and you cannot tell why.
- A thread needs a decision, payment, code, or secret to move.
- Priorities conflict and the board cannot hold both first.
- An item has been blocked past its agreed wait with no owner action.

## Board versus handover

The board is live state during work.
The handover is the note written when a session ends.
The board feeds the handover. The handover never replaces the board.
