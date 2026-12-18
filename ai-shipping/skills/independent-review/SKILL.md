---
name: independent-review
description: Run fresh-reviewer rounds on a change or release until clean, when work is ready to merge or ship and the builder must not grade its own work.
---

# Independent review

## Purpose

Get a verdict from a reviewer that never saw the build. The builder
knows what it meant. A fresh reviewer sees what is there. That gap
is where defects hide, so this skill protects the gap on purpose.

## The core rule

No session reviews its own work. Not the same session, not the same
agent with a new prompt, not a summary written by the builder. The
reviewer starts from the brief, the build and the evidence. It does
not start from the builder account of why the build is right.

If no fresh reviewer can run, say so plainly and stop. A skipped
review reported as done is worse than no review, because it buys
false confidence.

## When to use it

- Before a merge that reaches users.
- Before every release, as part of the ship check.
- After a fix for a high or critical finding.
- When the owner asks whether anyone else has checked this.

## When not to use it

- As a rubber stamp after the decision is already made.
- On a target that keeps changing. Freeze the build first.
- To re-argue agreed behaviour. The reviewer checks the build
  against intent. Intent changes go back to the owner.

## Inputs for the reviewer

- The brief: intent, users, and what must never happen.
- The exact build or commit. Named, frozen, reachable.
- How to run or open it, with test accounts where needed.
- Test results and the test list, as evidence to probe, not trust.
- Open findings from earlier rounds, with their status.
- The severity scale below, so rounds speak one language.

Keep builder reasoning out of the brief. Facts go in. Conclusions
stay out. If the builder wrote a handover, pass the facts and cut
the verdicts.

## Steps

1. Freeze the target. Record the build identifier.
2. Brief a fresh reviewer with the inputs above and nothing else.
3. The reviewer checks intent against build, probes the risky
   paths, reads the change, and tries to break the core journeys.
4. Collect findings in the fixed shape below. Reject vague ones.
   Send them back for a concrete case.
5. The builder fixes findings at the cause. Each fix lands with a
   test that failed before it, plus docs where behaviour changed.
6. A fresh round reviews the new build. The reviewer for a later
   round may be new again. Freshness beats continuity.
7. Repeat until a round finds nothing new above low severity and
   no high or critical finding remains open.
8. Record every round: build, reviewer, findings, fixes, verdict.

## Hunt the classes a quick read misses

Seeded-defect tests keep showing the same shape: obvious faults
get caught by everyone, including a bare agent. Review earns its
keep on the classes that hide. Probe each that the surface
touches, with a concrete case, not a worry:

- Silent data loss: a partial failure, retry or timeout that
  drops, duplicates or half-writes a record with no trace.
- Auth boundary: one user reaching another user's record by
  changing an id, a role check present in the page but absent
  on the server, a token that never expires or can be reused.
- Money: totals computed in the browser and trusted, floating
  point rounding, currency or tax applied twice or not at all.
- Time: local time stored where UTC belongs, clock-change weeks,
  a date edge at month or year end, a deadline in the wrong zone.
- Migration and rollback: a schema change the previous release
  cannot read, so rolling back breaks live data.
- Secrets: keys in the repo, in logs, in error messages, or a
  webhook accepted with no signature check.
- Retry and race: a charge or send retried with no idempotency
  key, two writers racing on the same record.
- Deletion and privacy: an account deleted while records and
  files remain, a privacy promise the code contradicts, backups
  that have never been restored.

Where the tools are installed, run
tools/check_defect_classes.py on the target first; it flags the
machine-checkable subset with locations. A clean scan is a floor,
not a verdict. Report which classes you probed, which the surface
does not touch, and which you could not reach.

## The one allowed skip

Only a wording, label or link change may skip a round, and only
with the owner agreeing in plain words for that change. Record the
skip. Any change that alters behaviour, data, access or money runs
a round. When in doubt, run the round. Rounds are cheap next to a
bad release.

## Severity scale

- Critical: data, money or access loss, or a secret exposed.
- High: a core journey breaks or gives a wrong result.
- Medium: a defect with a workaround, or a missing guard.
- Low: cosmetic or small friction.
- Note: recorded, no action now.

The exit bar uses this scale exactly: nothing new above low in the
final round, and zero high or critical open from any round.

## Output shape

- Verdict first: clean to proceed, fix and re-review, or blocked.
- Rounds run, with the build each round checked.
- Findings by severity, each with place, case and status.
- Fixes landed, each with its failing-first test.
- Skips taken, with owner agreement.
- What the reviewer could not reach or run, named plainly.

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

A clean verdict must survive one question: what did the reviewer
actually open, run and try? If the answer is only reading a summary,
the verdict is worth nothing. Say what was exercised. Name the
surfaces no round touched.

## Traps

- Briefing the reviewer with the builder conclusions.
- Letting the builder pick which findings count.
- Closing a finding because a fix was written, before a round
  confirms it on the new build.
- Counting repeated low findings as clean while they pile up.
  A pattern of lows can be one medium. Say so.
- Ending rounds because time ran out, then reporting clean.
  Report not finished instead. Honesty is the whole product here.

## Stop and ask the owner

Stop if a round needs a one-time code, a payment, or an
irreversible step. Stop if findings force a behaviour change the
owner never agreed. Stop if no fresh reviewer can run. In each
case, state the block, the options, and your recommendation.
