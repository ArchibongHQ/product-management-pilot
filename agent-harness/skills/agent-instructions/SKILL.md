---
name: agent-instructions
description: Write or trim the AGENTS.md or CLAUDE.md file every session reads, within a token budget, with reachable rules and no duplication. Not for task skills or session notes.
---

# Agent instructions

## Purpose

Keep the instruction file every session reads short, current,
and possible to follow.
This file is read at the start of every session, so every line
costs tokens and attention, every time.
A rule buried in a bloated file is a rule that will be missed.

## When to use it

- Setting up a new project or workspace for agent work.
- The instruction file has grown past what a session can hold.
- Sessions keep missing a rule that is written down somewhere.
- Two files state the same rule in different words.
- A retro produced a rule every session must follow.

## When not to use it

- The method fits one kind of task. That belongs in a skill.
- The content is state: status, dates, counts. That belongs
  on a status board or in a handover note.
- The content is a long reference. Link it. Do not inline it.
- You want to record a decision. Use a decision record,
  and put only the lasting rule here, if one survives.

## Inputs

- The current instruction files, all of them, including nested ones.
- Which sessions read which file, and in what order.
- Rules the owner has set, with dates, marked as owner rules.
- Evidence of rules being missed, duplicated, or contradicted.
- The token budget the owner accepts for always-read text.

Count the current cost before you edit. Measure, do not guess:
characters or tokens per file, and the total a session carries.

## The token budget

Set a budget and defend it:

- Pick a ceiling for always-read instructions, in tokens.
- Every addition must earn its place against that ceiling.
- When the file is at budget, a new rule displaces an old one,
  or moves to a skill that loads only when needed.
- Report the before and after cost with every edit.

Short is not the goal by itself. Reachable is the goal:
the right rule, read at the right moment, at a fair price.

## Reachable rules

A rule is reachable when a session will actually meet it:

- It sits in a file that session reads, not a sibling it skips.
- It is stated where the decision happens, or pointed to from there.
- It uses words the session can act on without extra context.
- Nested files override or extend the parent, and say so plainly.
- Links point to files that exist. Check them, do not assume.

Test reachability: start a cold session, give it a task the rule
governs, and see whether the rule shapes the work unprompted.

## No duplication

One rule, one home:

- Search all instruction files before adding a rule.
- If the rule exists, edit it there. Do not restate it elsewhere.
- Where another file needs it, link or name the home file.
- Duplicated rules drift. One gets updated, the other lies.
- Contradictions are defects. Resolve them, or ask the owner.

## Steps

1. Inventory every instruction file and who reads it.
2. Measure the token cost of the always-read set.
3. List rules by kind: owner rules, safety rules, workflow, style.
4. Cut state, history, and reference material. Link instead.
5. Merge duplicates into one home each. Delete the copies.
6. Move task methods into skills that load on demand.
7. Rewrite vague rules as actions a cold session can take.
8. Check every link and path still resolves.
9. Cold-test one or two governed tasks for reachability.
10. Report cost before and after, cuts made, and rules moved.

## Writing the rules

- One instruction per sentence. Short sentences. Active voice.
- Say what to do, then the reason in a few words, if it helps.
- Name the pause points: secrets, payments, one-time codes,
  irreversible steps, and owner decisions.
- State that secrets never go in chat or files, and where they live.
- Date owner rules. A dated rule can be revisited. An undated one
  looks eternal and nobody dares touch it.
- Examples beat adjectives. One concrete case per hard rule.

## Output shape

- The edited instruction file, or files, in place.
- A short report: token cost before and after, budget state.
- Rules cut, merged, or moved, each with its new home.
- Contradictions found and how they were resolved.
- Reachability checks run, with results.
- Anything left for the owner to decide, named plainly.

## Quality bar

- Always-read cost sits inside the agreed budget.
- Every rule has one home and no twin elsewhere.
- A cold session follows the top rules without prompting.
- No state, no secrets, no stale dates pretending to be current.
- The owner can read the whole file in a few minutes.

## Traps

- Appending every retro learning until the file is unreadable.
- Rules written for one past incident that tax every session.
- Style preferences stated as safety rules, diluting both.
- Paths and tool names copied from another machine, now wrong.
- Instructions that contradict a hook. The hook wins at runtime,
  so fix the text or the hook until they agree.
- Hiding a hard rule in a linked file nobody opens.

## Stop and ask

Stop and ask the owner when:

- A cut would remove or soften an owner rule.
- Two owner rules contradict each other.
- The budget cannot hold the rules the owner wants kept.
- A rule needs enforcement, not text. That is a hook decision.
