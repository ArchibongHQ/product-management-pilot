---
name: intended-vs-implemented
description: Compare what was intended against what was built, when a build finishes, a brief exists, or the owner asks whether the app does what was agreed.
---

# Intended versus implemented

## Purpose

Put the brief and the build side by side. List where they match,
where the build falls short, and where the build does extra things
nobody agreed. Extra behaviour is a finding too. Unagreed features
carry unagreed risk, cost and support load.

## When to use it

- A build finishes and the brief still exists.
- Before review rounds, so reviewers check the right target.
- When users report behaviour nobody remembers agreeing.
- When docs, screens and code tell three different stories.

## When not to use it

- With no written intent. Write the intent first, with the owner,
  then compare. Comparing against memory proves nothing.
- As a code quality review. That is code-review. This skill asks
  a different question: is this the thing we agreed to build?
- To relitigate decisions the owner already made. Record them as
  agreed and move on.

## Inputs you need first

- The brief, proposal or decision record, with dates.
- The exact build under check, named and reachable.
- The agreed screens or journeys, where they exist.
- Decisions made during the build, with who made them.
- Open questions the brief left for later, still marked open.

If intent changed during the build with owner agreement, use the
newest agreed intent and note the change. If it changed without
agreement, that is a finding, however good the change looks.

## Steps

1. Break the intent into single claims. One claim per line: who
   can do what, what the system must do, what it must never do,
   what it costs, what it stores, what it sends.
2. For each claim, find the evidence in the build. Open the screen.
   Run the journey. Read the code path. A claim with no evidence
   is not done. It is unproven.
3. Mark each claim: matches, falls short, does extra, or cannot
   tell. Cannot tell needs a reason and a way to settle it.
4. Hunt for extra behaviour. New fields collected, new emails
   sent, new charges, new sharing, new defaults. Each extra gets
   a line, with its risk in plain words.
5. Check the never list with extra care. Must never charge twice.
   Must never show one user another user data. Must never store
   what the brief said not to store. Prove each never, or flag it.
6. Check numbers. Prices, limits, quotas, dates and counts in the
   build against the brief. Numbers drift quietly and hurt loudly.
7. Check words users see. Labels, errors and emails against agreed
   wording where wording was agreed. Meaning first, polish second.
8. Rank gaps by user harm. A missing core journey outranks a
   wrong label. An unagreed charge outranks both.

## Severity scale

- Critical: the build does a never, or charges, exposes or deletes
  against intent.
- High: a core agreed journey is missing or wrong.
- Medium: a secondary claim falls short, or an extra adds risk.
- Low: wording, label or small behaviour drift.
- Note: intent was unclear, and the build chose reasonably. The
  owner still gets to confirm the choice.

## Output shape

- Verdict first: matches intent, gaps to fix, or owner decision
  needed before anyone can say.
- The claim list, each with status and evidence pointer.
- Extras found, each with risk and a keep or remove recommendation.
- Never list results, one line each, proven or flagged.
- Numbers checked, with any mismatch named exactly.
- Claims marked cannot tell, and what would settle each.

## Quality bar

Evidence means a place a second person can open: a screen, a run,
a record, a code path. The builder saying it works is not evidence.
Where you relied on reading code instead of running the journey,
say so. Reading proves intent in code. Running proves behaviour.

## Traps

- Treating the brief as a wish and the build as the truth.
- Checking only what the brief lists, never what the build added.
- Marking a claim done because a screen exists, without running
  the journey to its end, including its error path.
- Letting a demo on sample data stand in for real data behaviour.
  Sample data hides empty, huge and broken cases.
- Burying a critical extra under a long list of matches. Order
  the report by harm, not by brief order alone.

## Stop and ask the owner

Stop when intent and build disagree on money, access, data kept,
or anything sent to users. Stop when the brief itself is unclear
on a point that changes the verdict. Present the gap, the options
and your recommendation. The owner owns intent. You own the proof.
