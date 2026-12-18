# Discount banner: drop this version, do not ship, do not rerun it unchanged

## Decision

**Drop the 20 percent first-order discount banner in its current form. Do not ship it, and do not rerun the same test hoping for a cleaner answer.**

A redesigned offer, for example a smaller discount or a discount tied to a minimum basket, is a new hypothesis. It needs a new record, written and agreed before it starts, as set out below.

You own the ship decision. This is the recommendation to decide on.

## Why

### 1. The guardrail you set before the test was breached by a wide margin

- Guardrail: contribution margin per order must not fall more than 5 percent.
- Control margin per order: 212 rand. The lowest allowed value on that guardrail is about 201 rand.
- Banner margin per order: 141 rand. That is a fall of 71 rand, or about 33.5 percent.

That is not a borderline breach. A guardrail agreed before a run is a stop rule, whatever the headline metric does. Shipping now would mean overruling your own pre-set line after seeing a result the team likes. If you do overrule it, record that plainly as an owner overrule, with the reason, rather than calling the test a win.

Rerunning the same 20 percent banner does not fix this. The margin loss is built into the offer. Conversion would have to rise by about 50.4 percent relative to control just to keep margin per visitor level, because 212 divided by 141 is about 1.504. Even then, margin per order would still sit far below your guardrail unless basket size or mix changed a lot.

### 2. The conversion lift is promising but not proven

- Control: 27 first orders from 675 visitors, 4.0 percent.
- Banner: 41 first orders from 675 visitors, 6.1 percent.
- Difference: plus 2.1 percentage points, about plus 52 percent relative to the 4.0 percent baseline.

That looks large, but the sample is small. A simple 95 percent interval for the difference runs from about minus 0.3 to plus 4.4 percentage points. In plain terms, these three days are consistent with anything from almost no lift to a very large lift. Fourteen extra orders is the whole effect, so a handful of orders either way changes the story.

Two design faults widen that uncertainty further:

- **No success line and no kill line were set before the run.** Both fields are blank in the record. Without lines agreed in advance, "variant winning" is an opinion formed after the data arrived, not a test result measured against a standard.
- **The test was stopped early on a good day.** It was planned for 14 days and stopped on day three, after daily checks that went ahead, level, ahead. Stopping when the variant happens to be ahead is exactly how a lucky spike gets mistaken for a real effect. The day two reading, level, is a reminder of how much the picture moves at this volume.

### 3. The money per visitor is flat, not better

Your own note says margin per visitor matters, not conversion alone. Recomputing from the record:

- Control: 27 orders at 212 rand from 675 visitors is 8.48 rand of contribution margin per visitor.
- Banner: 41 orders at 141 rand from 675 visitors is about 8.56 rand per visitor.

That is a gain of about 0.08 rand per visitor, about 1 percent, well inside the noise of a three-day sample. Note that the record states margin per visitor is lower in the banner arm. The numbers in the same record give a slightly higher figure. Correct the record either way, because the next decision will rest on it. On the numbers as written, the banner bought more orders at much lower margin each and left total margin per visitor essentially unchanged. It has not shown it makes money. It also says nothing yet about whether discount-bought subscribers stay for a second or third order at full price, which is where a first-order discount usually has to earn its keep.

### 4. The mobile segment does not rescue the result

Mobile was one of six segments looked at after the test stopped, with 110 visitors per arm and conversion of 4.2 percent against 9.1 percent. That is roughly 5 orders against 10 orders. Picking the best-looking segment after the fact, from six tries, on counts that small, will almost always produce a winner even when nothing real is happening. Treat mobile as a hypothesis worth pre-registering next time if you believe it, not as evidence from this test.

### 5. Even the planned run was too small for the stated hypothesis

The hypothesis was a 20 percent relative lift, from 4.0 percent to 4.8 percent conversion. At about 450 visitors a day split evenly, detecting a lift that small with the usual standards (5 percent false-positive risk, 80 percent chance of detecting a real effect of that size) needs roughly 10,300 visitors per arm, or about 46 days of traffic. The planned 14 days would have given about 3,150 visitors per arm, enough to detect only a much larger lift, roughly 40 percent relative or more. The record also shows sample size was not worked out, or at least not recorded, before starting.

So the honest summary is: an underpowered test, stopped early, with no success or kill lines, breached its margin guardrail by a wide margin, and left margin per visitor flat. None of that supports shipping. It also does not prove a discount can never work. It proves this offer, at 20 percent, costs too much margin per order for the lift it plausibly delivers.

## What the next test record must contain before it starts

Write the record, date it, and have the decision owner agree it before any visitor sees the new offer. A record missing any of these is not ready to start.

1. **Hypothesis in one sentence.** Audience, change, expected effect, and reason. For example, in your own words: for new visitors, a smaller discount or a threshold offer lifts first orders because price is the barrier, without cutting margin per order beyond the guardrail. Name the exact offer, including discount size, any minimum basket, who is eligible, and how long the offer runs.
2. **The decision the test drives, and who makes it.** Ship to all visitors, shrink to a segment, retest with a stated change, or drop. Name you as decision owner and the date the decision will be made.
3. **Primary metric, defined exactly.** Given your economics, make contribution margin per visitor the primary metric, or keep first-order conversion as primary only alongside a hard margin guardrail. Either way define numerator, denominator, who counts as a visitor, the time window, the source system, and exclusions such as staff, test accounts, and bots, so two people compute the same number.
4. **Baseline for every metric, same definitions.** Conversion baseline is 4.0 percent. Add the baseline margin per order and margin per visitor over a stated recent period, from a named source. No baseline, no test. Measure first.
5. **Success line and kill line, agreed and dated before the run.** Success is the smallest effect worth shipping, stated in money terms where possible, for example margin per visitor at or above a named rand figure. Kill is the result at which the idea stops or returns for redesign. Moving these lines after results arrive invalidates the test.
6. **Guardrails with bounds, owners, and actions.** At minimum contribution margin per order with its bound (currently no more than 5 percent below control), plus any others you care about, such as refund rate, second-order rate within a named window, or support complaints. For each, name who watches it, how often, and what happens on breach. The default action on a guardrail breach is stop and report, whatever the primary metric says.
7. **Break-even arithmetic for the offer.** Before starting, show the conversion lift the offer needs just to keep margin per visitor level, given the expected margin per order under the discount. If that break-even lift is larger than the lift you honestly expect, redesign the offer instead of testing it.
8. **Sample size and duration that can actually decide.** State the smallest effect worth acting on, the visitors per arm needed to detect it, the expected daily traffic, and the resulting run length in whole weeks so weekday and weekend behaviour both count. If the honest run is longer than the decision can wait, say so in the record and either widen the audience, test a stronger offer, choose a stronger signal, or decide on judgement labelled as judgement. Do not run a test too weak to answer and then read the chart anyway.
9. **Stopping rule.** Fixed end date or fixed sample size, agreed in advance. No stopping early because the variant is ahead, and no extending because it is nearly there. If daily checks happen for guardrail safety only, say so, and name who may stop the test and on what grounds.
10. **Assignment and exposure rules.** Randomisation unit (visitor, session, or account), split ratio, how returning visitors keep their arm, who is excluded, and confirmation that control visitors cannot see the offer. State what the small run cannot prove, for example long-run retention, if the window is short.
11. **Segments named in advance, or none.** If mobile is a real belief, write it into the record before the run with its own expected effect and enough sample to judge it. Segments discovered after the run are hypotheses for the next test, never evidence for shipping.
12. **Retention window, if the discount case rests on it.** If the argument is that discounted first orders pay back on later full-price orders, define the second-order or 60 to 90 day contribution measure now, when it will be read, and whether shipping waits for it. Without this, a flat margin per visitor result has no second act.
13. **Result and decision section, left blank but structured.** Result against each line, uncertainty stated plainly, decision taken, and any owner overrule with its reason. Share the completed record with the team either way, so nobody reruns the same test in ignorance.

One practical consequence follows from point 8. At 450 visitors a day, a test that can detect a 20 percent relative conversion lift takes about six to seven weeks. If that is too long, the choices are to test an offer with a plausibly larger effect, accept a larger smallest worthwhile effect and the risk of missing a smaller real gain, or make the call on judgement and label it that way. A 14-day run read as proof is not on the list.

## Questions for you

1. Is the margin per order guardrail (no more than 5 percent below control) a hard line for any future offer, or would you replace it with margin per visitor over a named window, including later orders? Default if you stay silent: the guardrail stands as set, this banner stays dropped, and any new offer must be designed to fit inside it. A different answer changes the design target for the next offer, not the decision on this one.
2. Which redesigned offer should the team cost out first: a smaller first-order discount, or a discount tied to a minimum basket? Default if you stay silent: cost both on paper against the guardrail and the break-even lift, and test only the one that can plausibly clear both. Your answer changes which single offer gets built and tested.
3. Can a decision wait for a properly sized run of roughly six to seven weeks at current traffic, or must the next test decide inside a shorter window? Default if you stay silent: size the test honestly and let the record state the smallest effect it can detect, rather than repeating a short run read as proof. A shorter window changes the smallest effect worth acting on, and may mean deciding on judgement instead of testing.
