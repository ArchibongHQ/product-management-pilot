# Metric Definition

Detail for the metrics skill. Load when writing or auditing a
metric definition.

## The definition block

Every metric, north star or guardrail, gets one block:

- Name: short, plain, no jargon a new joiner must decode.
- Job: the decision this metric informs, in one sentence.
- Numerator: exactly what is counted, with the event or record
  that proves it happened.
- Denominator: exactly who or what it is divided by, if it is
  a rate. Counts say so plainly.
- Who counts: which users, customers, or accounts are in.
  Which are out: staff, test accounts, bots, free trials,
  refunded orders, or whatever fits the product.
- Time window: the period, the timezone basis if it matters,
  and whether the date used is start, completion, or payment.
- Source: the system of record, and known gaps in it.
- Unit: count, percent, currency, minutes, or other. Currency
  always named.
- Baseline: value, period measured, sample size.
- Target: range, date, lever, evidence. Blank until a baseline
  exists.
- Owner: who watches it and acts when it moves.
- Version: date of this definition. Changes make a new version.

## Worked shape, generic

A clinic booking product might define completed bookings per
active clinic per week. Numerator: bookings marked completed
by the clinic. Denominator: clinics with at least one booking
slot open that week. Out: test clinics and staff bookings.
Window: Monday to Sunday, clinic local time, completion date.
Source: booking records. Baseline before any target.

The shape travels. Swap in a shop, a course, a repair service,
or a software team and the same fields still force clarity.

## Audit checks

- Can a stranger recompute last period from this block alone?
- Does the numerator count value delivered, or mere activity?
- Can the number rise while users suffer? If yes, which
  guardrail fires, and who acts?
- Are exclusions written, or held in one person head?
- Did the definition change mid-trend without a new version?
- Is the baseline from the same definition as the target?

Any no answer is a defect to fix before the metric is quoted
to anyone.
