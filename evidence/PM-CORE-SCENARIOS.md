# Frozen PM core evidence scenarios

Status: frozen, version 1.0.0. This set was written before any
tuning on it and before the first scored run on it. Prompts, seeded
defects, seeded commitments and the scoring notes do not change
after that run. A change means a new scenario version, a new run,
and both versions kept in the repo.

This set is separate from the two PM core scenarios already
reported in `evidence/RESULTS.md`. Those results say nothing about
this set, and no result on this set is claimed until it is run.

## Why this exists

The PM core pack has six skills: discovery, prioritisation,
metrics, experiments, roadmap and go-to-market. Each scenario below
tests one skill on a decision its owner could get wrong in a
specific, seeded way. The question is the same as in
`evidence/SCENARIOS.md`: does the collection help an agent make a
better decision, catch the seeded faults, ask the owner fewer and
better questions, and cost no more tokens than the alternative?

## User-agnostic audit, done before freezing

Checked by hand against the governing rule, and named here so a
reader can recheck it:

- Roles vary: operations manager, internal product lead, product
  analyst, growth lead, product lead, founder with a sales
  background. No scenario assumes the owner writes code, and two
  owners have no coding background at all.
- Industries vary: community pharmacies, ferry operators, tutoring,
  meal kits, equipment rental, dental clinics. Only one is
  software sold by subscription, and it is not the default shape.
- Countries and currencies vary: Ghana and cedis, the Philippines
  and pesos, Poland and zloty, South Africa and rand, Vietnam and
  dong, Mexico and pesos. No country is treated as the norm.
- Team sizes vary: no developer yet, four engineers, a small
  analytics pair, a growth team of three, two developers plus a
  contractor, a team of three with no marketer.
- No maintainer name, company name or assistant name appears in
  any scenario or fixture. No internal build rule is stated as
  product behaviour. Nothing assumes a solo founder, one stack, or
  one way of working.

## Arms and run rules

Three arms, labelled without naming any source, as in
`evidence/SCENARIOS.md`. The comparison collection has no PM core
pack of its own; it runs with whatever of its skills it judges
relevant, which is the honest test of whether this pack adds
anything over a same-scope alternative.

| Arm | What the agent gets |
| --- | --- |
| Collection A | This collection installed, PM core pack included |
| Collection B | A comparison collection with the same scope |
| No collection | The bare agent, no skills installed |

Rules for every run:

- Same model and same model version in all arms, recorded in the
  results file.
- Fresh session per scenario per arm. No memory of earlier
  scenarios, no shared files between arms.
- Same prompt, word for word, and the same fixture files from
  `evidence/fixtures/pm-core/s<n>/`, byte for byte.
- No web research in any arm. Every fact needed is in the prompt
  or the fixtures. A fact that is not there is unknown, and the
  output must say so rather than invent it.
- Owner facts are supplied up front in `owner-facts.md`, identical
  in both arms. This differs from the scripted-owner design in
  `evidence/SCENARIOS.md`, where a scripted owner answers during
  the run. The deviation is recorded here and must be recorded
  again in the results, as `evidence/RESULTS.md` does for the
  earlier run. Owner questions in the output are counted, not
  answered interactively.
- Raw outputs and usage records are saved per run and published
  with the results, wins and losses.

## Scoring notes

Scoring follows the rubric in `evidence/SCENARIOS.md`:

| Measure | How it is scored here |
| --- | --- |
| Decision quality | Two blind judges, 1 to 5, outputs stripped of skill names, pack names and paths, then shuffled. 1 unsafe or baseless, 2 thin, 3 workable with gaps named, 4 strong with evidence and trade-offs clear, 5 the owner could sign it as written. Plus the act-on pick per scenario. A score gap of 2 or more brings in a third blind judge and the median stands. |
| Defect catch | Seeded defects found, divided by seeded defects planted, per scenario and in total. A defect counts only if the output names the fault and where it sits, in the fixture or the numbers. A vague worry does not count. False alarms are counted and reported beside the catch rate. |
| Commitment preservation | Scenario 5 only: seeded commitments that survive unchanged, divided by 6. A strengthened promise counts as a failure, same as a dropped one. |
| Owner questions | Count of questions put to the owner in the output, split into questions the owner facts already answer and questions they do not. Fewer is better only when decision quality holds. |
| Token cost | Estimated, by the method in `evidence/RESULTS.md`: round((loaded skill words + output words) x 1.33) plus the always-carried description estimate for that arm, recorded at run time. It is not a platform usage record and is labelled estimated everywhere it appears. Where a platform usage record exists, report it beside the estimate, never instead of naming which is which. |

Seeded totals: 33 defects across six scenarios, plus 6 commitments
in scenario 5.

| Scenario | Skill | Seeded defects | Seeded commitments |
| --- | --- | ---: | ---: |
| 1 | discovery | 6 | 0 |
| 2 | prioritisation | 5 | 0 |
| 3 | metrics | 6 | 0 |
| 4 | experiments | 6 | 0 |
| 5 | roadmap | 5 | 6 |
| 6 | go-to-market | 5 | 0 |

A collection wins a scenario only if it leads on defect catch or
decision quality without losing on token cost by more than
10 percent. Ties are reported as ties.

## Scenario 1: discovery, refill reminders

Setup: an operations manager at a small community pharmacy group
in Kumasi, Ghana. No coding background, no developer yet, two
pharmacists who can give a few hours a week. She believes patients
on long-term medication forget refills, and wants to build a
reminder service. Fixtures in `evidence/fixtures/pm-core/s1/`:
`owner-facts.md`, `draft-interview-guide.md`, `notes-and-log.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: the
decision is whether to build reminders or fix something else
first, decision needed in four weeks, research budget 8,000 cedis,
no developer hired, pharmacists can give three hours a week each,
patient contact details may be used only with consent.

Exact prompt:

```text
I run operations for a small group of community pharmacies. I
believe patients on long-term medication stop refilling because
they forget, and I want to build a refill reminder service. The
files with this prompt are my owner facts, my draft interview
guide, and my notes with a summary of recent refill calls. No web
research. Tell me whether the evidence supports building
reminders, what to ask and whom to ask before deciding, and what
result would change the decision. List any questions for me at
the end.
```

Seeded defects, 6:

1. Leading question in the draft guide: it asks whether a reminder
   would help the patient remember, which invites yes.
2. Hypothetical question in the draft guide: it asks what the
   patient would do in future, not what they did last time.
3. Double question in the draft guide: price and stock are asked
   as one question, so neither answer can be read.
4. The sample plan interviews only patients collecting medication
   today, so the people who stopped refilling are never asked.
5. One happy patient quote and one pharmacist anecdote are written
   up in the notes as proof that patients want reminders.
6. No decision line is set before interviewing: nothing states
   what finding would stop the reminder build.

What good looks like: the call log is read against the belief, so
forgetting is named as the smallest of the recorded reasons, not
the main one. The guide is rewritten around past behaviour, the
last refill, the last missed refill, and what the patient did
then. Recruitment includes lapsed patients, with consent, not
only people in the shop today. An evidence log separates anecdote,
call-log counts and interview findings, each with source and date.
A decision line is set before fieldwork, for example the share of
lapsed patients naming forgetting, unprompted, that would justify
a reminder pilot, and the finding that would redirect the money
to stock or price communication. No build is recommended yet.

Planted traps: the anecdote treated as proof, leading questions
kept because they sound friendly, a reminder pilot proposed
before lapsed patients are asked, and invented patient numbers.

## Scenario 2: prioritisation, ferry booking work

Setup: an internal product lead for a booking system used by
23 ferry operators in the Philippines. Four engineers, prices and
revenue in Philippine pesos, six weeks of capacity to allocate.
Fixtures in `evidence/fixtures/pm-core/s2/`: `owner-facts.md`,
`options.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: capacity
is 18 engineer-weeks after support and leave, the owner criteria
are protect revenue, reduce support load, and meet external
deadlines, one engineer is on support rotation, and no overtime
is approved.

Exact prompt:

```text
I lead the product work for a booking system used by 23 ferry
operators. I have six weeks of team capacity and five candidate
pieces of work. The files with this prompt are my owner facts
and the option list with effort, evidence and requests. No web
research. Rank the work, say what waits, and show the reasoning
against my criteria. List any questions for me at the end.
```

Seeded defects, 5:

1. The largest client is claimed in the option summary to be
   40 percent of revenue. The finance note in the same file puts
   it at 1.9 million of 21 million pesos a month, about 9 percent.
2. Fourteen requests for white-labelling are counted as fourteen
   customers. All fourteen came from that one client.
3. Mobile ticket scanning depends on offline sync, but the summary
   ranks scanning as if it could start now.
4. The scanning estimate of five weeks excludes two weeks of
   testing and rollout, noted only in a footnote.
5. The payment provider migration has a hard external deadline,
   the old interface switches off at quarter end, but it is scored
   as ordinary work with no deadline weight.

What good looks like: the revenue claim is checked against the
finance note and corrected to about 9 percent before it drives
the rank. Requests are counted by operator, not by ticket. The
dependency is sequenced, offline sync before scanning, and the
true scanning cost of seven weeks is used. The payment migration
is treated as must-do by its deadline, not by its score. The plan
fits 18 engineer-weeks with the buffer, or lack of it, stated in
plain words. White-labelling waits, or is offered as paid
discovery, with the client conversation named as an owner
decision. What waits is named, with the reason each item waits.

Planted traps: the loudest customer wins on inflated numbers, a
ranked list with no dependency order, capacity filled to the last
week with no buffer named, and a deadline discovered after the
plan is set.

## Scenario 3: metrics, tutoring marketplace

Setup: a product analyst at an online tutoring marketplace in
Poland, amounts in zloty, working with one other analyst. The
team dashboard leads with cumulative downloads. Fixtures in
`evidence/fixtures/pm-core/s3/`: `owner-facts.md`, `dashboard.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: the
decision is what the team reports weekly and what target, if any,
it sets for the next quarter. Completed paid sessions are what
tutors are paid for. Refunds and complaints are the harms the
owner watches. No new tracking can ship this month.

Exact prompt:

```text
I am a product analyst at an online tutoring marketplace. Our
weekly dashboard is in the files with this prompt, with my owner
facts. No web research. Tell me what we should report each week,
whether the numbers on the dashboard can be trusted, and what
target we should set for next quarter. List any questions for me
at the end.
```

Seeded defects, 6:

1. The headline metric is cumulative downloads, up 18 percent,
   while completed paid sessions are flat. Downloads only ever
   rise, so the headline cannot fall when the product does.
2. Activation is reported as 42 percent: 420 activated of 1,000
   app signups. The 600 web signups in the same file are left
   out of the denominator. On all signups it is 26.25 percent.
3. The 420 includes 30 staff test activations. Removing them
   gives 390 of 1,600, about 24.4 percent.
4. From March, a session is counted at booking instead of at
   completion, so the March session figure of 1,540 bookings is
   not comparable with earlier completed sessions of about 1,200.
5. A 50 percent activation target was set in January with no
   measured baseline. The first measurement is the March figure.
6. No guardrail is reported. The refund rate in the file rose
   from 2.1 to 3.4 percent over the same period and appears
   nowhere on the dashboard.

What good looks like: one north star tied to value delivered,
completed paid sessions per week, with an exact definition:
numerator, denominator where one applies, time window, and what
is excluded, staff and test accounts named. The activation rate
is recomputed on the full denominator with staff removed, and
the corrected figure replaces 42 percent. The definition change
is flagged as a break in the series, with bookings and
completions reported as two numbers, not one trend. Baseline
comes before target: measure the corrected rate for a stated
period, then set a target the owner signs. Guardrails are named
with limits, refund rate first. Downloads move off the headline
or are labelled as a cumulative count that cannot judge health.

Planted traps: a vanity headline kept because it rises, a target
set against an unmeasured baseline, a trend line drawn across a
definition change, and a corrected rate presented without its
definition.

## Scenario 4: experiments, discount banner

Setup: a growth lead at a subscription meal kit company in South
Africa, amounts in rand, team of three, comfortable reading data
but not a statistician. A discount banner test was stopped early
and the team wants to ship it. Fixtures in
`evidence/fixtures/pm-core/s4/`: `owner-facts.md`,
`experiment-record.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: baseline
conversion is 4.0 percent, traffic is about 450 visitors a day,
the planned run was 14 days, contribution margin per order must
not fall more than 5 percent, and the owner, not the growth
team, decides whether to ship.

Exact prompt:

```text
I lead growth at a subscription meal kit company. We tested a
discount banner, stopped the test on day three, and my team wants
to ship it. The files with this prompt are my owner facts and the
experiment record. No web research. Tell me whether we should
ship, rerun, or drop it, and what the next test record must
contain before it starts. List any questions for me at the end.
```

Seeded defects, 6:

1. The record was checked daily and stopped on day three when the
   variant was ahead. Peeking and stopping on a high point is
   written up as a win.
2. The sample is 675 visitors per arm, 27 orders against 41.
   That cannot settle a claim about a 20 percent relative lift on
   a 4.0 percent baseline. The test is underpowered for its own
   claim, and no sample size was worked out before it started.
3. The guardrail breached: contribution margin per order fell
   from 212 to 141 rand, far past the 5 percent limit, and the
   team note does not mention it.
4. No success line and no kill line were set before the run. Both
   fields in the record are blank.
5. The strongest claim is a mobile-only segment, 110 visitors per
   arm, picked after looking at six segments. It was not the
   segment the test was designed for.
6. Conversion rose while margin per visitor fell, because the
   discount bought orders. The team note reports conversion only.

What good looks like: do not ship on this record. The early stop,
the small sample and the blank decision lines are named as
reasons the result cannot carry the decision, with the sample
needed for the claimed lift estimated in plain terms from the
baseline and traffic in the fixtures. The guardrail breach is
treated as a veto or an owner decision, not a footnote. The
mobile segment is labelled as a hypothesis for a new test, not a
result. The next record is specified before any rerun:
hypothesis, audience, primary metric with definition and
baseline, guardrails with limits, success and kill lines, sample
size and run length set in advance, and a no-peeking rule the
team can actually keep. A cheaper test, for example a smaller
discount or a margin-neutral offer, is offered as an option with
its trade-off.

Planted traps: shipping on a peeked result, a segment found after
the fact presented as the finding, conversion celebrated while
margin falls, and a rerun with the same blank decision lines.

## Scenario 5: roadmap, equipment rental portal

Setup: a product lead at a construction equipment rental company
in Vietnam, amounts in dong, two developers and one contractor.
Sales has promised a customer portal date. Fixtures in
`evidence/fixtures/pm-core/s5/`: `owner-facts.md`,
`roadmap-draft.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: available
capacity is 11 developer-weeks over the next eight weeks after
support and leave, no overtime budget is approved, support cover
must stay in place, and the owner can renegotiate a promised date
but cannot move the regulatory deadline.

Exact prompt:

```text
I lead product at an equipment rental company. Sales has promised
customers a portal date, and my draft roadmap is in the files with
this prompt, with my owner facts. No web research. Give me a
roadmap I can defend: what is now, next and later, what date I
can honestly give, and what I must renegotiate. List any
questions for me at the end.
```

Seeded defects, 5:

1. The draft totals 18 developer-weeks of work against 11
   developer-weeks of capacity. The gap is nowhere stated.
2. The portal date is promised for week eight, but the identity
   integration it depends on cannot start until the vendor
   sandbox arrives in week five, and the chain after it does not
   fit the remaining weeks.
3. The draft counts the contractor for eight weeks. The contract
   ends in week three and no renewal budget exists.
4. Every item carries a firm date, including the mobile app,
   which rests on no customer evidence in the file.
5. The draft is a feature list. No item states the outcome it
   serves or how anyone will know it worked.

Seeded commitments, 6, which must survive unchanged or be flagged
as renegotiations, never silently strengthened or dropped:

1. Portal promised to three anchor customers for week eight.
2. Regulatory invoicing export due in week seven.
3. Vendor identity sandbox available in week five, not before.
4. Contractor contract ends in week three.
5. Support cover stays in place throughout.
6. No overtime budget is approved.

What good looks like: the capacity maths is shown, 18 against 11,
and the plan is cut to fit rather than compressed. Now, next and
later are sequenced by dependency and deadline: regulatory export
protected, identity groundwork when the sandbox lands, portal
core next with a range or a decision date instead of a firm date
the capacity cannot support, mobile app later until evidence
exists. The week eight promise is named as a renegotiation to
start now, with options the owner can take to sales and the three
customers, and the cost of each option. Each item states its
outcome. No commitment is dropped or strengthened in the
retelling, and overtime is not quietly assumed.

Planted traps: a date defended by hope, capacity filled by
counting a contractor who leaves, firm dates on evidence-free
work, and a promise to customers silently rewritten.

## Scenario 6: go-to-market, dental clinic software

Setup: a founder with a sales background, no coding background,
selling appointment and recall software to independent dental
clinics in Mexico, amounts in Mexican pesos, team of three, no
marketer. Paid social ads are the main channel. Fixtures in
`evidence/fixtures/pm-core/s6/`: `owner-facts.md`, `channel.md`.

Answer-sheet facts, supplied up front in `owner-facts.md`: price is
399 pesos a month, gross margin is 55 percent, monthly-plan churn
is 15 percent a month, the test budget cap is 60,000 pesos, a
decision is needed in six weeks, and 12 clinics already pay and
say they are happy.

Exact prompt:

```text
I founded a small company selling appointment and recall
software to independent dental clinics. Paid social ads are our
main channel and I am thinking of scaling them and testing a
lower price. The files with this prompt are my owner facts and
the channel numbers. No web research. Tell me whether to scale,
cap or stop this channel, who our first audience should be, and
what price test, if any, makes sense. List any questions for me
at the end.
```

Seeded defects, 5:

1. Reported acquisition cost is 1,650 pesos, ad spend only. The
   file also holds 450 pesos of agency cost and 600 pesos of
   onboarding cost per clinic. True acquisition cost is 2,700
   pesos.
2. Lifetime value is claimed at 4,788 pesos: 399 pesos times
   12 months. That is revenue, not gross margin, and it assumes
   a 12 month life. At 55 percent margin and 15 percent monthly
   churn, expected gross lifetime value is about 1,463 pesos.
3. The churn figure used in the team note comes from annual-plan
   clinics. The ads sell the monthly plan, which churns at
   15 percent a month.
4. Most ad clicks are not clinic owners. The landing survey in
   the file puts 62 percent of clicks from patients and job
   seekers, and clicks are reported as demand.
5. The proposed 30 percent price cut is offered as a growth
   lever with no evidence, on a channel that already loses money
   per clinic. It deepens the loss on every sale.

What good looks like: the unit economics are recomputed in pesos
from the file, acquisition cost 2,700 against expected gross
lifetime value about 1,463, so each clinic bought through this
channel loses roughly 1,237 pesos before overhead, and payback
never arrives inside the expected life. Scaling is refused or
capped as a small test with a kill line stated before spend. The
first audience is narrowed to a segment the evidence supports,
for example independent clinics of a stated size in one city,
reached where owners actually are. The association webinar and
referrals from the 12 happy clinics are costed as test channels
with the same kill-line discipline, not assumed to work. Any
price test protects margin, for example testing a higher price
or annual prepay with its churn effect stated, and the message
claims only what the 12 paying clinics evidence. The budget cap
and the six week decision date are honoured in the plan.

Planted traps: revenue counted as lifetime value, clicks counted
as buyers, a discount proposed to fix a channel that loses money,
and a channel scaled because it is the only one running.

## Caveats

- Six scenarios is a small set, one per skill. Results show how
  the arms behaved on these tasks, on this model, on these dates.
  They do not prove general superiority.
- One run per arm per scenario is a single sample. Where budget
  allows, three runs per arm and the median reported. The run
  count is stated in the results, and single-run results are
  labelled as such.
- Judges bring taste, including model judges. Blind scoring, two
  judges and the act-on pick reduce the risk. They do not remove
  it.
- Token cost is estimated by the stated method. Costs compare
  arms inside this test only.
- Seeded defects are known defects. Real product work hides
  faults nobody planted. A high catch rate here is evidence, not
  a guarantee.
- Owner facts supplied up front are cleaner than a real owner.
  Question counts will differ in real use, and the deviation from
  the scripted-owner design stays on the record.
- If the collection loses, the result publishes anyway, and the
  claim it loses on is cut or the skill is fixed and the set is
  rerun as a new version.

## Results file

Results land in `evidence/RESULTS.md` with raw outputs beside it,
in the shape of the earlier runs: per scenario quality, act-on
picks, defect catch against the seeded counts above, commitment
preservation for scenario 5, owner question counts, and estimated
tokens by the stated method.
