---
name: metrics
description: Chooses a north star and guardrails, defines each metric exactly, baseline before target. Use to define success. Not analytics tooling or dashboards.
---

# Metrics

## Purpose

Choose one north star metric that tracks value delivered, add
guardrails that must not break while chasing it, and define
each metric exactly enough that two people computing it get
the same number. Baseline first, target second. A target with
no baseline is a wish.

## When to use

- A team cannot say, in one number, whether the product is
  working.
- A launch or experiment needs its success measure defined
  before it runs.
- Different reports give different numbers for the same thing.
- A growth push risks quietly harming quality, trust, or cost.

## When not to use

- Wiring analytics events, pipelines, or dashboards. Use
  product-analytics for implementation.
- Designing the test that moves a metric. Use experiments.
- Ranking options. Use prioritisation, with metrics as inputs.
- Financial reporting or accounting definitions. Those belong
  to the people accountable for the books.

## Inputs

- The product promise: who gets what value, and how often.
- Current data: what is measured today, from which source, with
  what known gaps.
- The decisions these metrics must inform, and how often.
- Harms to guard against: churn, complaints, cost, abuse,
  quality drops, support load.
- Any target already promised to anyone, with its source.

## Steps

1. Start from value, not activity. The north star counts the
   moment a user gets the promised value, as close to that
   moment as data allows. Signups, visits, and clicks are
   inputs. They are not value delivered.
2. Test the candidate. Ask: if this number rises, are users
   plainly better off? Can the team move it without harming
   users? Does it resist gaming? A metric that rises when
   users suffer fails, however easy it is to measure.
3. Add guardrails. Pick the few numbers that must stay inside
   agreed bounds while the north star grows: quality, trust,
   cost per user, support load, or similar. Each guardrail
   gets a bound and an owner who acts when it breaks.
4. Define every metric exactly. Numerator, denominator, who
   counts, time window, source system, and exclusions such as
   staff accounts, test data, and bots. Write it so a stranger
   can recompute it. Detail: references/metric-definition.md.
5. Measure the baseline before setting any target. Same
   definition, a stated period, enough volume to be stable.
   If no baseline exists, the first job is measuring one, and
   the target waits. Say how long that takes.
6. Set targets as ranges with dates and reasons. Tie each
   target to a lever the team controls and the evidence that
   the lever moves the number. A target copied from a rival or
   a round number is labelled as such.
7. Agree the review rhythm. Who looks, how often, and what
   change in the number triggers what action. A metric nobody
   acts on is decoration. Retire it.
8. Record definitions where the team will find them, versioned.
   When a definition changes, old numbers keep the old label.
   Silent redefinition is how trends lie.

## Output shape

- North star: name, exact definition, why it tracks value.
- Guardrails: definition, bound, owner, action on breach.
- Baseline for each metric: value, period, source, gaps.
- Targets: range, date, lever, evidence. Or a plain note that
  the baseline must come first, with the date it will exist.
- Review rhythm and the action each movement triggers.
- Definition record location and version.

## Quality bar

- Two people computing from the definition get the same number.
- The north star cannot rise while users plainly suffer,
  unless a guardrail fires.
- Every target sits on a measured baseline with the same
  definition.
- Each metric names the decision it informs. Orphans are cut.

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

- Vanity numbers that only rise: total signups, total downloads.
- A north star the team cannot influence this quarter.
- Averaging away the users who matter most. Segment before
  concluding.
- Targets set before baselines, then defended as commitments.
- Guardrails with no bound, no owner, and no action.
- Redefining a metric mid-trend and comparing across the seam.

## Stop and ask rules

- Stop when the data cannot support the chosen metric. Say what
  is missing, what measuring it costs, and offer the closest
  honest proxy, labelled as a proxy.
- Ask when two candidate north stars imply two different
  strategies. That is an owner decision, not a measurement one.
- Stop when a target would require harming users or breaking a
  guardrail to hit. Report the conflict. The owner decides.
- Never present a number without its definition, period, and
  source. If a number cannot be sourced, write not publicly
  available or not yet measured, whichever is true.
