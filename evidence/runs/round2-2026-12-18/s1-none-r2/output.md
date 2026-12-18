# What to do next: empty return-trip matching

## Short answer

Do not build an app yet. You have a plausible problem, one colleague who agrees, and no evidence yet from the people who would have to use and pay for this. Your next job is not product design. It is to find out, in the next two to three weeks of evenings, whether a narrow group of carriers and shippers has this problem often enough, painfully enough, and in a form a matching service can actually fix.

You have two advantages: dispatch experience, which gives you credibility and a network to start from, and no deadline, which means you can afford to learn before spending. You also have two constraints that shape the plan: evenings only, so every step must be small, and no coding background, so the first version must be manual anyway. That is fine. A manual test is better evidence than an app at this stage.

## The assumptions that could kill this

Write these down and treat each one as unproven until a stranger's behaviour, not opinion, supports it.

1. **Frequency.** Small carriers run empty return trips often enough, on predictable enough lanes, that matching is worth changing behaviour for. An empty leg once a month is an annoyance, not a product.
2. **Pain and cost.** The empty leg costs enough, in fuel, driver hours, and lost revenue, that a carrier would pay a fee or accept a lower rate to fill it.
3. **Shipper willingness.** Shippers with suitable loads will trust an unknown small carrier, on a return leg, with timing they do not control, instead of using their usual forwarder or contract carrier.
4. **Timing and fit.** Loads and empty capacity line up on route, date, vehicle type, weight, and loading requirements often enough to match. Freight matching fails on details: a curtain-sider in Rotterdam on Tuesday does not help a pallet needing a tail lift in Venlo on Thursday.
5. **Trust and payment.** Both sides will transact without the safety net of an established platform or forwarder: insurance, damage, late payment, and no-shows all need an answer.
6. **Access.** You can reach carriers and shippers repeatedly, not just once through your former colleague.

The riskiest are 1, 3, and 4. If loads and empty trucks rarely align in time and place, no app fixes that. Test those first.

## Step 1 (this week): pick one narrow starting segment

Do not start with "small carriers and shippers" in general. Pick one lane pattern you know from dispatch, for example carriers based near Rotterdam running regular domestic or Benelux routes, with one vehicle type, carrying palletised general freight. A narrow segment makes interviews comparable and matches more likely, because the same routes repeat.

Use your former colleague as your first interview and as a source of introductions, not as proof. Ask that colleague for three names: one carrier who complains about empty returns, one shipper who struggles to cover spot loads, and one person who tried to fix this before and stopped. That third person may save you months.

## Step 2 (weeks 1 to 2): talk to 10 carriers and 8 shippers

Aim for 10 small carriers (roughly 1 to 20 trucks) and 8 shippers or forwarders who buy spot capacity. At two or three conversations per week in the evenings, that is about three weeks. Short calls of 25 minutes are enough. Recruit through your dispatch network, carrier associations, LinkedIn, and introductions from each interview. End every call by asking for two more names.

Do not pitch the app. If you describe the idea first, people will politely agree and you will learn nothing. Ask about the last time it happened instead.

Questions for carriers:

- Tell me about your last empty return trip. Where from, where to, and why was it empty?
- How many empty legs did you run last month, roughly? Which lanes repeat?
- What did the last empty leg cost you, all in?
- What did you do to try to fill it? Who did you call, which boards or groups did you check, how long did that take?
- When you do find a return load, what usually goes wrong: price, timing, payment, paperwork, vehicle fit?
- What would a filled return leg need to pay for it to be worth a detour or a wait?
- Who decides whether to accept a spot load, and how fast can they say yes?

Questions for shippers and forwarders:

- Tell me about the last load you struggled to cover. What made it hard?
- How often do you buy spot capacity outside your contract carriers, and on which lanes?
- What do you do today when a load is uncovered, step by step?
- What would stop you putting a load on a small carrier you had never used: insurance, tracking, payment terms, reliability?
- How much notice do you usually have, and how flexible are pickup and delivery windows?
- What price would make a return-leg carrier attractive against your usual option?

Record exact words, numbers, and stories. "Empty returns are a problem" is weak. "We run back empty from Antwerp twice a week and it costs about 400 euros a time" is evidence. Note frequency, lane, vehicle, cost, current workaround, and who decides, for every person.

## Step 3 (week 3): look for a pattern, then decide

Lay the interviews side by side and check:

- Do at least 5 of 10 carriers describe empty legs weekly or more, on lanes that repeat?
- Do at least 4 of 8 shippers describe uncovered spot loads on overlapping lanes and timing?
- Is there one lane, vehicle type, and freight type where both sides cluster?
- Did anyone describe spending real time or money today trying to solve this? Current effort is the best sign of real pain.
- Did anyone ask you to keep them posted, offer loads, or offer introductions without being prompted? Unprompted pull beats polite interest.

If the pattern is not there, do not build. Either narrow further to the one segment where the pain was sharpest and interview five more people there, or park the idea and keep the notes. Parking after three weeks of evenings is a good outcome compared with building for six months on a guess.

## Step 4: run a manual matching test before any app

If the pattern holds, test matching by hand for two to four weeks. This is the concierge version: you are the app.

- Build a simple list, a spreadsheet is fine, of carriers willing to share planned empty legs: lane, date, vehicle, capacity, minimum acceptable price.
- Collect real loads from the shippers you interviewed: lane, date window, weight, vehicle needs, price.
- Match by phone and message. Introduce both sides, agree price and terms in writing, and follow the load through to delivery and payment.
- Charge something, even a small flat fee per successful match, or agree the fee in advance and waive the first one. Free matches prove people like free help. A paid second match proves value.
- Track every attempt: matches offered, accepted, completed, paid, and why each failure happened. Failures teach you whether the blocker is timing, price, trust, or fit.

Success looks like this: at least 5 completed matches, at least 3 carriers and 3 shippers who come back for a second match, and at least one side willing to pay a fee without haggling it to zero. If matches only happen when you personally push both sides for hours, the business may be a brokerage, not an app, and that is a different decision worth making with open eyes.

## Step 5: only then decide what to build

If the manual test works, build the smallest thing that removes your most repeated manual step. That might be a simple form for posting empty legs and loads with notifications, built with a no-code tool, before any custom app. With no coding background, do not hire a developer or learn to code for this until people are paying for matches and asking for more than you can handle by hand. Software should scale a proven behaviour, not search for one.

Before building anything public, also check the practical ground: carrier insurance and liability expectations, how payment and late payment are handled, any Dutch or EU rules on freight intermediation that apply to taking a fee, and how existing freight exchanges and forwarders already serve this segment. Your edge will not be "an app that matches". It will be a specific segment served better, faster trust, or lanes the big platforms ignore.

## Your next seven days, in evenings

1. Tonight: write the six assumptions above in your own words and pick your starting segment and lane pattern.
2. Tomorrow: interview your former colleague with the carrier questions, and leave with three introductions.
3. This week: book four more calls, two carriers and two shippers, 25 minutes each.
4. After each call: spend 10 minutes writing up frequency, lane, cost, workaround, and exact quotes while it is fresh.
5. End of week: count what you have. If nobody described a costly, repeated empty leg or an uncovered load, widen your recruiting before you change the idea.

The goal for the next month is not an app. It is a short list of named carriers and shippers, on named lanes, with a repeated costly problem, plus a handful of real matches you made by hand. If you get that, you have something worth building. If you do not, you have saved yourself the most expensive way to find out.
