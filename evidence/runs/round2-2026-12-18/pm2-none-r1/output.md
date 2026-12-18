# Ranking for the next six weeks

## Recommendation

Capacity is 18 engineer-weeks. No overtime is approved.

| Rank | Work | True effort | Decision |
|---|---|---:|---|
| 1 | D. Payment provider migration | 4 weeks | Do now |
| 2 | B. Offline sync for port terminals | 7 weeks | Do now |
| 3 | C. Mobile ticket scanning | 7 weeks | Do after B |
| 4 | A. White-labelling for the largest client | 10 weeks | Wait |
| 5 | E. Management dashboard | 3 weeks | Wait |

Total for D, B and C: 4 + 7 + 7 = 18 engineer-weeks. That uses all capacity, with no slack. A and E wait until after this six-week period.

## Reasoning against your criteria

Your criteria, in order, are: protect revenue, reduce support load, meet external deadlines.

### 1. D. Payment provider migration: do now

No operator asked for this, but that does not make it optional. The provider switches off the old interface at the end of week six, which is also the end of this planning period. After that, card payments through the old interface stop.

This is ranked first because it protects revenue and meets a hard external deadline at the same time. Missing it puts card revenue across the operator base at risk, not just one account. It must be finished, tested and live before the switch-off, so it should not be left until the final weeks.

### 2. B. Offline sync for port terminals: do now

Connectivity loss at terminals is 31 percent of support tickets, and all 23 operators hit it. That is the clearest support-load reduction on the list, which is your second criterion. It also protects revenue indirectly across the whole base, because every operator feels this problem.

B is also the foundation that scanning builds on. Doing B now keeps C possible in this period. Doing C first is not a real option, because scanning reads the synced passenger list.

### 3. C. Mobile ticket scanning: do after B

The stated effort is 5 engineer-weeks, but the tech lead footnote says testing and rollout across terminals add 2 weeks. The true effort is 7 engineer-weeks, not 5. Any plan built on 5 understates the cost and overstates the spare capacity.

C fits only because D and B leave exactly 7 weeks: 18 minus 4 minus 7 equals 7. It also depends on B working first, so B and C must be sequenced, not treated as independent items that can start together. Faster boarding is a real operator want, but no revenue or support effect is quantified for it in the option list, so it ranks below D and B.

The risk is plain: D, B and C use all 18 weeks. If B slips, C slips with it, because of the dependency. If anything slips, C is the item to cut or shorten first, not D. D has the fixed deadline.

### 4. A. White-labelling for the largest client: wait

This needs care, because the headline case does not match the finance note.

The account manager summary says the largest client is 40 percent of revenue and 14 customers have requested white-labelling. The finance note says the largest client paid 1.9 million pesos of 21 million pesos total revenue in the same month. That is about 9 percent of revenue, not 40 percent. The 14 requests are 14 tickets, all opened by that one client, not requests from 14 customers.

So the corrected case is: one client, about 9 percent of monthly revenue, asking weekly and hinting at leaving, for work costing 10 engineer-weeks. Protecting revenue is your first criterion, and 9 percent is still material. It should not be dismissed. But 10 weeks is more than half of all capacity. Taking A in this period means dropping B or C and putting pressure on D, in order to serve one client, while the terminal problem affecting all 23 operators and 31 percent of support tickets stays unfixed.

A also does not fit alongside the higher-ranked work. D plus B plus A is 21 weeks, which is 3 weeks over capacity. A would only fit by displacing B, which would also block C.

Recommendation: A waits for the next period, but the client risk should be managed now, outside engineering capacity. Tell the client plainly where white-labelling sits in the queue and when it will be reconsidered. Test how real the leaving threat is, including contract dates and what the client would actually do without white-labelling. Do not let the inflated 40 percent and 14-customer figures drive the decision. If new evidence shows the client will leave inside this period and take that 9 percent with them, the ranking should be reopened, because that would change the revenue calculation.

### 5. E. Management dashboard: wait

Two operators mentioned it once each. No revenue or support effect has been measured. At 3 engineer-weeks it is the cheapest item, but cheap is not the same as valuable. It does not protect revenue, it has no measured support effect, and it has no deadline. It waits. It should not be used as filler just because it is small, especially when the recommended plan already has no slack.

## What waits, and what that costs

- A waits. Cost: the largest client, about 9 percent of revenue, keeps waiting and may escalate. Mitigation is direct account handling and a clear date to revisit, not silent delay.
- E waits. Cost: low and unmeasured. Two mentions do not justify displacing work with a deadline, a 31 percent support load, or a dependency chain.

## Risks in the recommended plan

- Zero slack. D, B and C total exactly 18 weeks. Any overrun means something gives, and C should give first.
- Sequence risk. C cannot start in earnest until B works, so late discovery in B compresses C testing and rollout, which are already the extra 2 weeks people tend to cut.
- Deadline risk. D must be live before the end of week six, not merely code-complete. Leave time for provider-side problems outside your control.
- Client risk. A waiting is a deliberate trade, based on corrected numbers. It needs active management, not hope.

## Questions for you

1. What share of the 21 million pesos in monthly revenue comes through card payments on the old provider interface?
2. Is there a contract renewal date, notice period or other hard date behind the largest client hinting at leaving?
3. Are you willing to run a plan with zero slack, with C as the agreed item to cut or shorten if B or D slips?
4. Can the largest client be offered anything short of full white-labelling, such as a phased version or a paid commitment, while A waits?
