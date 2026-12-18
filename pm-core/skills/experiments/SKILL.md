---
name: experiments
description: Designs the smallest test of a product hypothesis, with success and kill criteria set before running. Use before committing. Not A/B testing tool setup.
---

# Experiments

## Purpose

Turn a belief into the smallest honest test, with the success
line and the kill line written before the test runs. The point
is a decision the owner can trust, including the decision to
stop. A test that cannot fail is a launch with extra steps.

## When to use

- A costly build rests on a belief a small test could check.
- Two plausible directions and no evidence to choose between
  them.
- A price, message, or onboarding change needs proof before it
  reaches everyone.
- The team keeps debating the same question with the same data.

## When not to use

- Setting up A/B testing tools, flags, or analytics plumbing.
  Use product-analytics for implementation.
- Defining the metric itself. Use metrics first, then test.
- Interviewing users about a problem. Use discovery.
- Shipping a decided change to everyone. That is a release,
  with release checks, not an experiment.

## Inputs

- The hypothesis in one sentence: for this audience, this
  change causes this effect, because of this reason.
- The metric that judges it, defined exactly, with a baseline.
  No baseline, no experiment. Measure first.
- Guardrails that must not break during the test.
- Who can be exposed, how many, and for how long, honestly.
- The decision the result will drive, and who makes it.

## Steps

1. Write the hypothesis so it can lose. Name the audience, the
   change, the expected effect on one primary metric, and the
   reason it should work. Vague hopes produce vague results.
2. Set success and kill criteria before running. Success: the
   smallest effect worth acting on. Kill: the result at which
   the idea stops, shrinks, or returns to discovery. The owner
   agrees both lines up front. Moving them after results is
   the most common way teams lie to themselves.
3. Design the smallest run that can cross those lines. Fewest
   users, shortest time, least build. A landing page, a manual
   service behind a simple front, a price shown to a small
   group, or a feature for one segment can all beat a full
   build. State what the small run cannot prove.
4. Check the test can actually decide. With the baseline, the
   audience size, and the smallest effect worth acting on, can
   this run tell success from noise in the time allowed? If
   not, widen the audience, lengthen the run, pick a stronger
   signal, or admit the question needs discovery instead. Do
   not run a test too weak to answer and then read tea leaves.
5. Write the record before starting: hypothesis, audience,
   smallest run, metric definition, baseline, success line,
   kill line, guardrails, start and decision dates. The checker
   script beside this skill validates the record shape:
   scripts/check_record.py. Detail on fields:
   references/experiment-record.md.
6. Run it clean. No peeking to stop early on a lucky day, no
   quiet changes mid-run, no cherry-picked segments after the
   fact. If a guardrail breaks, stop and report, whatever the
   primary metric says.
7. Decide on the record. Compare the result with the lines set
   in step 2, state the uncertainty plainly, and record the
   decision: proceed, shrink, retest with a stated change, or
   stop. A stopped idea with a clean record is a success of
   the method.
8. Share the result either way, with the record attached, so
   the next team does not rerun the same test in ignorance.

## Output shape

- Hypothesis, audience, and the decision it drives.
- Primary metric with exact definition and baseline.
- Success line and kill line, agreed before the run.
- Smallest run design, and what it cannot prove.
- Guardrails and the stop rule if one breaks.
- Result against the lines, uncertainty, decision recorded.

## Quality bar

- The kill line exists, in writing, dated before the run.
- The run could plausibly cross either line. A test rigged to
  pass proves nothing.
- Baseline and result use the same metric definition.
- The decision follows the record, or the record shows why the
  owner overruled it.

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

- Setting criteria after seeing results.
- Testing five changes at once and crediting the favourite.
- Reading a tiny sample as proof because the chart looks good.
- Stopping early on a spike, or extending until it passes.
- Guardrails watched by nobody.
- Running the test, then building the full thing regardless.

## Stop and ask rules

- Stop when there is no baseline. Measure one first, or shrink
  the claim to what discovery can settle.
- Stop when the test could harm users, break trust, or breach
  law or platform rules. Redesign it or drop it. The owner
  approves any test that touches pricing or existing customers.
- Ask when the smallest honest run costs more than the decision
  is worth. Deciding on judgement, labelled as judgement, can
  be the right call.
- Never expose real users to a test the owner has not seen,
  with its kill line attached.
