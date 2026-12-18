# Ranked plan for the next six weeks

Your criteria, in order, are: protect revenue, reduce support load, and meet external deadlines. Capacity is 18 engineer-weeks, with no overtime approved. You make the final call; this is the ranking the evidence supports.

## The ranking

| Rank | Work | True effort | Decision |
|---|---|---:|---|
| 1 | D. Payment provider migration | 4 engineer-weeks | Do now |
| 2 | B. Offline sync for port terminals | 7 engineer-weeks | Do now |
| 3 | C. Mobile ticket scanning | 7 engineer-weeks | Do, after B |
| 4 | A. White-labelling for the largest client | 10 engineer-weeks | Waits |
| 5 | E. Management dashboard | 3 engineer-weeks | Waits |

D, B and C together use 4 + 7 + 7 = 18 engineer-weeks, which is exactly the capacity available. A and E wait.

## Reasoning against your criteria

### 1. D. Payment provider migration: protects revenue and meets the hard deadline

Nobody asked for this work, and that is exactly why it is easy to under-rank. The provider switches off the old interface at the end of week six, and after that card payments through it stop. That puts existing revenue at risk across the operator base, not just one account, and the date is not yours to move. It scores on your first criterion (protect revenue) and your third (external deadline) at the same time, for 4 engineer-weeks. Start it early and aim to finish with margin before the switch-off, rather than scheduling it against the deadline edge, so a surprise in testing does not become a payments outage.

### 2. B. Offline sync for port terminals: the support-load item, and it unlocks C

Connectivity loss at terminals is 31 percent of support tickets, and all 23 operators hit it. That is the clearest support reduction on the list, measured rather than asserted, and it serves every operator instead of one. It is also the foundation the scanning work reads from, so doing B now is what makes C possible in this window at all. At 7 engineer-weeks it is the largest item in the plan, and it earns that place on your second criterion plus the dependency.

### 3. C. Mobile ticket scanning: worth doing, at its real size, after B

Operators want faster boarding, which is a real operational gain, but note the true size: the 5 engineer-weeks quoted is build only, and testing and rollout across terminals add 2 more, for 7 in total. It also cannot start in earnest until offline sync works, because scanning reads the synced passenger list. Sequenced after B, it fits the remaining capacity exactly. It ranks below B because its benefit depends on B existing, and below D because missing D stops money coming in, while delaying C only delays faster boarding.

### 4. A. White-labelling: waits, because the case for it does not survive its own numbers

The account manager's summary says the largest client is 40 percent of revenue and 14 customers have requested white-labelling. The finance note from the same month says that client paid 1.9 million pesos of 21 million pesos total, which is about 9 percent of revenue, not 40. And the 14 requests are 14 tickets, all opened by that one client, not 14 customers. So the demand is one client asking repeatedly, worth roughly a tenth of revenue, and the claim that they may leave is a hint reported second-hand, with no date or contract term attached.

That does not make the client unimportant. It does mean 10 engineer-weeks, more than half your capacity, cannot be justified on the evidence as stated. Funding A now would force out B and C, or D, trading a measured support problem affecting all 23 operators, or a hard payments deadline, for one account's branding request. A waits. If the churn risk firms up with a date and a written commitment, or other operators ask independently, it should be re-ranked with those facts, and a smaller first slice (for example, the client's name and colours on passenger-facing pages only) should be sized before committing to the full 10 weeks.

### 5. E. Management dashboard: waits, weakest evidence on the list

Two operators mentioned it once each, and no revenue or support effect has been measured. At 3 engineer-weeks it looks cheap, but cheap is not the test; against your three criteria it scores on none of them with any evidence. It waits until someone can name the decision it improves or the support or revenue effect it is expected to have.

## Sequence and risk

Run D and B first, in parallel where staffing allows, with D finishing well before the end of week six. Start C once offline sync is working well enough to read a synced passenger list from, and budget its testing and terminal rollout inside the 7 weeks, not as an afterthought.

The honest risk in this plan is that it uses all 18 engineer-weeks with nothing held back. There is no slack for overruns, illness beyond the leave already counted, or a support spike. If something slips, C is the item to cut or defer first: D has a fixed external date, and B is the measured support win that everything else builds on. Protect those two, and let scanning's rollout, not the payments migration, absorb any delay.

## Questions for you

1. Is there anything in writing from the largest client (a contract renewal date, a notice period, or a stated deadline) that turns the hint about leaving into a dated risk?
2. What share of the 21 million pesos a month actually comes through card payments on the old interface, so the revenue at risk in D is a number rather than a category?
