Skills loaded: discovery, prioritisation, metrics, experiments, roadmap (from ~/workspace/scratch/pmp-build/product-management-pilot/pm-core/skills/)

# What to do first

Do none of the three yet. Not the mobile app, not group classes, not a price cut.

Your problem is not a shortage of ideas. It is that churn is rising and you do not know why. Each of the three ideas assumes a different cause:

- A mobile app assumes students leave because practice or access between lessons is too hard.
- Group classes assume students leave because lessons feel lonely, too intense, or too expensive per hour.
- A price cut assumes students leave because the price in euros is too high for the value they feel.

All three assumptions are currently unsupported. Building all three at once would spend your two part-time teachers' time, cut revenue, and leave you unable to tell which change helped or harmed. With 400 paying students and no analyst, your scarcest resource is focused attention. Spend the first two weeks finding the cause, then test one fix.

## Now: two weeks of discovery and a baseline

**1. Define churn exactly and get a baseline before setting any target.**

Use one spreadsheet. No new tooling. For each of the last six months, or as many as your payment records allow, record:

- Monthly churn rate: students who cancelled or failed to renew during the month, divided by paying students at the start of that month. Exclude staff and free trials. State the source, for example your payment provider export.
- The same rate split by how long the student had been with you (first month, months two to three, longer), by teacher, and by level or language if you teach more than one.
- Attendance: lessons attended divided by lessons booked, for students who stayed and for students who left.

This split matters more than the headline rate. Churn concentrated in the first month points at expectations, onboarding, or early progress. Churn after three months points at plateau, boredom, scheduling, or price at renewal. Churn tied to one teacher or one time slot is a different problem again. If you cannot reconstruct six months, say so plainly, start the count now, and treat the first full month as the baseline. A target set before a baseline is a wish.

**2. Interview for past behaviour, not future promises.**

Talk to three groups, in this order:

- 10 to 15 students who left in the last 60 days. They are the evidence. Interviewing only happy current students about a churn problem is the classic trap.
- 5 current students who have missed lessons recently or reduced their bookings. They are at risk.
- 5 long-term students who renew reliably. They show what is working.

Keep each call to 20 minutes. You run them, not the teachers, so teaching time is protected. Ask about the past: When did you first think about leaving? What happened in the lesson or week before that? What did you try instead? What did leaving cost you or save you? What would have had to be different in that specific week? Do not pitch the app, group classes, or a discount, and do not ask "would you use this?" or "would you stay if it were cheaper?" People predict their own behaviour badly, and polite praise is not demand.

Log one row per claim in the spreadsheet: the claim, who said it (no names in any shared summary), the date, and the kind: observed fact, your judgement call, inference, or unsupported assumption. Separate the problem from the requested solution. "I want an app" is a clue. "I forgot everything between Tuesday lessons and felt I was wasting money" is a problem you can solve several cheaper ways.

**3. Agree the decision line before the interviews start.**

Write it down while it is still cheap to be honest. For example, as your call to adjust: "If at least half of recent leavers describe the same main reason, we test a fix for that reason first. If reasons are scattered with no pattern, we fix the earliest churn point in the student journey first, because that is where the most students are lost." Do not move this line after seeing the results.

## How the three ideas rank today

Criteria, fixed before scoring: evidence it addresses the real churn cause, cost to build and run, teacher time consumed, time to learn whether it worked, and how hard it is to reverse.

| Option | Evidence today | Cost and capacity | Time to learn | Reversibility |
|---|---|---|---|---|
| Discovery plus baseline | Directly targets the unknown | Your time only, two weeks | Two weeks | Fully reversible |
| Group classes | Unknown. Could help practice and belonging, could hurt attention and scheduling | Uses scarce part-time teacher hours every week it runs | Four to six weeks for a manual pilot | Reversible if run as a pilot |
| Price cut | Unknown. Only helps if price is the proven cause | Immediate revenue loss on 400 students, in euros, every month | One renewal cycle, and the result is confounded by who the lower price attracts | Hard. Raising prices back loses trust |
| Mobile app | Unknown. The most expensive way to test a practice or access problem | Build plus ongoing maintenance, support, and app store upkeep, with no analyst and no spare team | Months before churn data means anything | Hard. Sunk cost and student expectations |

The ranking flips on one unknown: the actual churn cause. That is exactly why discovery comes first. A ranking that flips on one guess is a research task, not a decision.

## Next: one small test of the leading cause

Once discovery names a leading cause, test the smallest fix by hand before building anything. Write the test record before it starts:

- Hypothesis in one sentence: for this group of students, this change causes this effect, because of this reason.
- Primary metric, defined exactly as above, with its baseline.
- Success line: the smallest effect worth acting on.
- Kill line: the result at which the idea stops or returns to discovery.
- Guardrails, start date, and decision date.

Match the test to the cause you actually find. Illustrative branches:

- If students forget between lessons and feel progress is invisible: teachers send a short written recap and three practice prompts after each lesson, by email or message, for four weeks, to one group of students. No app. Success is higher attendance and renewal in that group than in a similar group without recaps.
- If students want speaking practice and community: run one weekly group conversation class, manually scheduled, for a small invited group, for four weeks. Watch attendance, whether one-to-one bookings fall, and teacher hours per student.
- If price at renewal is the proven cause: test a targeted offer to the segment that is leaving, for example a pause option or a smaller lesson bundle, rather than cutting prices for all 400 students. Any test touching pricing or existing customers needs your explicit approval of the exact offer first.
- If scheduling is the cause: test flexible rescheduling for one group before touching price or product.

Be honest about sample size. With 400 students, monthly churn counts are small, so a few students either way can look like a trend. Do not run a tiny split test and read tea leaves. Use a longer window, compare against your baseline and a similar untreated group, and judge on a leading signal you can see sooner, such as attendance and booking rate over four weeks, with renewal as the confirming signal. State in the record what the small run cannot prove.

## How you will know it worked

Pick one north star that tracks value delivered, not activity: the number of paying students who attend at least one lesson each week. If that rises, students are getting the teaching they pay for. Signups, app downloads, and lesson bookings alone are inputs, not value.

Guardrails that must not break while you chase it, each with a bound you set from the baseline and an action if it breaks:

- Monthly churn rate, as defined above.
- Revenue per paying student per month, in euros. This catches a price cut that buys retention too dearly.
- Teacher hours per attending student. This catches group classes or manual recaps quietly eating your only capacity.
- No-show rate and refund or complaint count. These catch quality or trust damage.

Review one page, weekly, for 30 minutes: north star, four guardrails, and the evidence log. That is the whole analyst job for now. A metric nobody acts on is decoration, so each number needs a trigger: for example, if teacher hours per student rise for two straight weeks, the pilot shrinks or stops, whatever attendance says.

Set targets only after the baseline exists, as a range with a date and the lever that should move it. Until then, the honest target is: baseline measured, leading cause named, one test decided on its record.

## What to stop doing

- Stop planning all three changes at once. One change at a time, or you learn nothing.
- Stop the mobile app work entirely until evidence shows a problem that only an app solves and a manual version has already worked. Later means uncommitted, not promised.
- Stop any broad price cut. It is the hardest change to reverse and it pays every student, including the ones who would have stayed.
- Stop adding group classes to the regular timetable. A small invited pilot, if discovery supports it, is the most you should run.
- Stop asking students what they would use or pay for in the future. Ask what happened last time.
- Stop reporting vanity numbers such as total signups. Report attending paying students, churn, and revenue per student.
- Stop spending teacher time on anything that is not teaching or the one test. With two part-time teachers, every admin hour is a lesson hour lost.

## The sequence, plainly

- Now, weeks one to two: baseline spreadsheet, 20 to 25 interviews, decision line agreed up front, leading churn cause named with evidence for and against.
- Next, weeks three to six: one manual test of one fix, success and kill lines written before it starts, weekly one-page review.
- Later, uncommitted: group classes, pricing changes, or an app, each only if the test evidence brings it back. The trigger to reorder is evidence, not enthusiasm.

The weakest assumption in this plan is that recent leavers will talk to you and remember why they left. If fewer than five agree, lean harder on the behavioural split in your baseline, especially attendance in the weeks before leaving, and interview at-risk current students instead. If the evidence says none of the three ideas addresses the real cause, say so and fix the real cause. A stopped idea with a clean record is a success, not a failure.
