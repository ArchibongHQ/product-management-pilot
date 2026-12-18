# Ranking for the next six weeks

## Decision frame

- What is ranked: five candidate pieces of work for the booking
  system used by 23 ferry operators.
- Period: the next six weeks.
- Capacity: 18 engineer-weeks after support rotation and leave.
  No overtime is approved.
- Who picks: you. This is a recommendation with the trade-offs
  shown, not a final decision.

## Your criteria, fixed before scoring

In your stated order:

1. Protect revenue.
2. Reduce support load.
3. Meet external deadlines.

Revenue is about 21 million Philippine pesos a month across all
operators.

## Recommendation

Do these three, in this rank order:

1. **D. Payment provider migration** (4 engineer-weeks)
2. **B. Offline sync for port terminals** (7 engineer-weeks)
3. **C. Mobile ticket scanning** (7 engineer-weeks in total)

Total: 4 + 7 + 7 = 18 engineer-weeks. That uses the full
capacity, with no slack.

**What waits: A. White-labelling for the largest client, and
E. Management dashboard.**

Sequencing note: rank is not the same as start order. Offline
sync must be working before scanning can read the synced
passenger list, so B starts first in the chain and C follows it.
D must be finished by the end of week six, when the provider
switches off the old interface, so D cannot be left to the end
without a dated plan and buffer.

## Reasoning against your criteria

### 1. D. Payment provider migration: do it

- Protect revenue: high. After the end of week six, card
  payments through the old interface stop. The share of the
  21 million pesos a month that arrives by card is unknown, so
  the exact amount at risk is unknown, but the stop itself is
  stated as certain.
- Reduce support load: no measured effect is given. Unknown,
  not zero by assumption.
- External deadline: hard. End of week six, set by the provider.
- Cost: 4 engineer-weeks.
- Demand: no operator has asked for it. That does not lower it.
  Operators do not ask for payment plumbing until it breaks,
  and by then the revenue is already stopped.
- Cost of waiting: waiting past week six is not a delay, it is
  a payment outage. This is the one option that cannot wait.

### 2. B. Offline sync for port terminals: do it

- Protect revenue: indirect. No revenue figure is given, so
  this is an inference, not a measured fact. It affects all
  23 operators, which is the whole customer base.
- Reduce support load: high, and measured. Connectivity loss
  at terminals is 31 percent of support tickets, the largest
  single support cause named in the options.
- External deadline: none stated.
- Cost: 7 engineer-weeks.
- Dependency value: it is the foundation the scanning work
  builds on. Doing B now makes C possible. Doing C first is
  not an option.
- Cost of waiting: another six weeks of the top support cause
  across every operator, and scanning stays blocked behind it.

### 3. C. Mobile ticket scanning: do it, after B

- Protect revenue: no measured effect is given. Operators want
  faster boarding. That is demand evidence, not a revenue
  figure.
- Reduce support load: no measured effect is given. Unknown.
- External deadline: none stated.
- Cost: 7 engineer-weeks, not 5. The 5 weeks is build only.
  Testing and rollout across terminals add 2 weeks, per the
  tech lead. The ranking uses 7.
- Dependency: needs offline sync working first, because it
  reads the synced passenger list.
- Why it takes the last slot: D and B use 11 of 18 weeks,
  leaving 7. C fits exactly at its true cost of 7, it serves
  operators generally rather than one client, and B has just
  removed its blocker. The alternative use of those 7 weeks is
  E at 3 weeks, which leaves 4 weeks unused against weaker
  evidence, or part of A, which cannot be finished in 7 weeks
  at a 10 week estimate.

### 4. A. White-labelling for the largest client: waits

This is the loudest request and it loses on your own criteria
once the numbers are checked.

- The account manager summary says the largest client is
  40 percent of revenue and 14 customers have requested
  white-labelling.
- The finance note for the same month says that client paid
  1.9 million pesos of 21 million pesos total. That is about
  9 percent of revenue, not 40 percent.
- The 14 requests are 14 tickets, all opened by that one
  client. That is one customer asking repeatedly, not
  14 customers asking.
- Protect revenue: real but smaller than claimed. The revenue
  at risk if the client leaves is up to 1.9 million pesos a
  month. The client asks weekly and has hinted at leaving.
  A hint is not a contract date, a renewal condition, or a
  notice period. The probability of leaving, and when, are
  unknown.
- Reduce support load: no effect is given. Fourteen tickets
  from one client is request volume, not a support cause
  across operators.
- External deadline: none stated.
- Cost: 10 engineer-weeks, more than half the whole period.
  A plus B plus D is 21 weeks, which does not fit in 18.
  Fitting A in means dropping B, dropping D, or both.
  Dropping D breaks a hard external deadline and stops card
  payments. Dropping B keeps 31 percent of support tickets
  and blocks C. Neither trade serves your first two criteria.
- Cost of waiting: the client keeps asking, and the leaving
  hint stays unresolved for six weeks. That risk is real and
  should be managed directly with the client, with a dated
  answer, rather than by displacing work that protects all
  23 operators. Waiting also teaches something: whether the
  hint hardens into a written condition with a date.
- What brings it back: a written renewal or churn condition,
  a contract date, evidence that other operators want it, or
  a scoped version that costs far less than 10 weeks. Any of
  those reopens the ranking.

### 5. E. Management dashboard: waits

- Protect revenue: no measured effect.
- Reduce support load: no measured effect.
- External deadline: none.
- Demand evidence: two operators mentioned it once each, out
  of 23 operators. That is the weakest evidence in the list.
- Cost: 3 engineer-weeks. Cheap is not the same as worth it.
  It only fits by displacing C or by using slack that does
  not exist in this plan.
- Cost of waiting: low on current evidence. Waiting teaches
  whether more operators ask, and what decision the dashboard
  would change.
- What brings it back: repeated requests from several
  operators, or a named decision it would improve with a
  measurable revenue or support effect.

## Summary table

| Rank | Option | Weeks | Protect revenue | Reduce support | Deadline | Call |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | D. Payment migration | 4 | High, card payments stop | Unknown | Hard, end of week 6 | Do |
| 2 | B. Offline sync | 7 | Indirect, all 23 operators | High, 31 percent of tickets | None | Do |
| 3 | C. Ticket scanning | 7 total | Unmeasured, operator demand | Unknown | None | Do, after B |
| 4 | A. White-labelling | 10 | Up to 1.9m pesos a month, about 9 percent | None given | None stated | Waits |
| 5 | E. Dashboard | 3 | Unmeasured | Unmeasured | None | Waits |

## Trade-offs in plain words

The recommended plan protects card payments for everyone,
removes the largest named support cause for all 23 operators,
and then spends the exact remaining capacity on faster
boarding that the sync work has just unblocked.

What it starves: the largest single client does not get
white-labelling this period, and the dashboard does not get
built. The client risk is the honest cost of this plan. It is
accepted because the checked figures show about 9 percent of
revenue and one requesting customer, against a hard payment
deadline and a support cause hitting every operator.

The runner-up plan, doing A, would buy goodwill with one
client at 10 weeks and would force out either the payment
migration or offline sync. That trades a possible loss of
about 9 percent of revenue for a certain payment stop or a
continued top support cause. On your criteria, in your order,
that trade loses.

## Sensitivity: what could flip this

- If white-labelling is a written condition of renewal or
  staying, with a date inside or near this period, A rises
  sharply. Even then it does not fit beside B and D, so the
  choice becomes dropping B and C, cutting the scope of A,
  or finding capacity that is not currently approved.
- If the provider grants a written extension past week six,
  D could move later in sequence, but it should not drop out
  of the plan on a verbal assurance.
- If scanning testing and rollout grow beyond the added
  2 weeks, C no longer fits. The plan has zero slack, so any
  overrun in B, C, or D comes straight out of C first, since
  D has a hard date and B carries the support evidence.
- If the 31 percent ticket share is stale or counts tickets
  that sync would not fix, B weakens. Nothing in the files
  says that, so it is taken as observed fact.

## Risks in the plan itself

- Zero slack: 18 weeks of work in 18 weeks of capacity. One
  incident, one overrun, or extra leave breaks C. Protect D
  first, B second, and treat C as the flex item.
- Engineer-weeks are not elapsed time. B then C is a chain,
  and the files do not state how many engineers can work on
  each piece at once. The capacity sum fits, but the chain
  still needs a staffing check against the six calendar weeks.
- The client conversation cannot wait six weeks even though
  the build does. Someone senior should give that client a
  dated, honest answer now.

## Questions for you

1. Is white-labelling a written condition of the largest
   client renewing or staying, with a date, or is it a hint
   only? Default applied: hint only, so A waits. A written
   condition with a near date would change the recommendation
   and force a choice about dropping B and C or cutting the
   scope of A.
2. Can offline sync and then scanning be staffed so the chain
   finishes inside six calendar weeks, given one engineer is
   always on support rotation? Default applied: yes, based on
   the 18 engineer-week capacity sum. If the chain cannot fit
   in elapsed time, C moves to the next period and the freed
   weeks should not automatically go to E without stronger
   evidence.
