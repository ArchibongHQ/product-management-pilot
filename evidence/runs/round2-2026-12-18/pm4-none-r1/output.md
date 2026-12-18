# Discount banner: do not ship it as tested

## Recommendation

**Do not ship the 20 percent banner to all visitors. Drop this
variant as designed, and only rerun if the offer itself changes**
(for example a smaller discount, a minimum basket, or a targeted
audience) so it can pass your margin guardrail. Rerunning the same
banner for longer would only measure the conversion lift more
precisely. It would not fix the margin problem, because that problem
is built into the offer.

## Why

**1. The guardrail already failed, by a lot.** You set the line
before the test: contribution margin per order must not fall more
than 5 percent. It fell from 212 rand to 141 rand, a drop of about
33 percent. The floor implied by your guardrail was about 201 rand.
This is not a close call that more data might reverse. A 20 percent
first-order discount mechanically cuts margin per order, so a longer
run would keep failing this line.

**2. The conversion lift is not proven yet.** The banner arm
converted at 6.1 percent (41 of 675) against 4.0 percent (27 of 675)
for control. That looks like a large relative lift, about 52
percent, but on only 68 orders in total it is well within the range
chance can produce. A standard two-sided test puts it at roughly
p = 0.08, short of the usual 0.05 bar, and that calculation does not
even penalise the early stop. The team checked daily (ahead, level,
ahead) and stopped on a good day, three days into a planned 14. That
pattern inflates false positives: if you stop whenever the variant
is ahead, you will often ship noise.

**3. The money per visitor barely moved, and the record disagrees
with itself.** The record says margin per visitor is lower in the
banner arm, but its own numbers say otherwise: control is
27 x 212 / 675 = 8.48 rand per visitor, and the banner is
41 x 141 / 675 = 8.56 rand per visitor. That is about 1 percent
higher, which is effectively flat and far inside the noise on 68
orders. So even taking the numbers at face value, the banner bought
more orders at much lower margin for roughly the same contribution
per visitor, before counting any effect on repeat orders. For a
subscription business that last point matters: discount-acquired
customers may cancel sooner, and this test measured nothing about
second orders or retention.

**4. The mobile segment does not rescue it.** Mobile was one of six
segments looked at after the stop, with about 110 visitors per arm,
which means roughly 5 orders against 10. Slicing results after the
fact across several segments will almost always find one that looks
good by chance. Treat mobile as a hypothesis for a future test, not
as evidence from this one. The claim in the record that mobile is
"clearly where the banner works" is not supported.

**5. The planned run was too small for the stated hypothesis
anyway.** The hypothesis was a 20 percent relative lift, from 4.0 to
4.8 percent. Detecting an effect that size reliably (80 percent
power, 5 percent significance) needs roughly 10,300 visitors per
arm. At about 450 visitors a day split evenly, that is about 46
days, not 14. Fourteen days gives about 3,150 per arm, which can
only reliably detect a lift of roughly 1.4 percentage points or
more, about 35 percent relative. So the test as planned could not
have confirmed its own hypothesis, and the three days actually run
(675 per arm) could detect only very large effects.

## What the next test record must contain before it starts

Nothing should launch until these are written down and agreed, in
the record, before any visitor is assigned:

1. **Decision and owner.** The decision the test informs (ship,
   rerun, or drop), who decides, and the date the decision will be
   made.
2. **Hypothesis with a mechanism.** Who the offer is for, why it
   should change behaviour, and the expected size of the effect, not
   just its direction.
3. **One primary metric.** For this business that should be
   contribution margin per visitor (or per eligible visitor), not
   conversion alone, since conversion can rise while money falls.
   State exactly how it is calculated and over what window.
4. **Guardrail metrics with hard lines.** Margin per order floor,
   plus any others that can veto a ship decision, such as second
   order rate, cancellation before the second box, refund rate, and
   support contacts. Each needs a numeric line set in advance.
5. **Success, kill, and inconclusive lines.** The result that means
   ship, the result that means drop, and what happens if the result
   lands between them. No blank lines this time.
6. **Sample size and duration, worked out in advance.** Baseline
   rate, smallest effect worth shipping for, significance and power,
   visitors needed per arm, and the calendar duration that implies
   at current traffic. Duration must cover full weeks so weekday and
   weekend behaviour are both represented. If the required run is
   too long, change the offer or the smallest worthwhile effect
   before starting, not the standards afterwards.
7. **Stopping rule.** A fixed end, or a pre-agreed sequential method
   if early stopping is truly needed. Daily peeking with a stop when
   ahead is banned. State who may stop the test early and for what
   (for example a broken checkout or a guardrail breach), separate
   from stopping because it looks like it is winning.
8. **Audience and assignment.** Who is eligible (new visitors only,
   or all visitors, and how returning and existing customers are
   handled), the randomisation unit, the split, and how assignment
   stays consistent for a returning visitor.
9. **Segments, declared in advance.** At most a small number, named
   before launch with the reason each might differ. Anything found
   outside that list is a hypothesis for the next test, labelled as
   such.
10. **Follow-up window for subscription effects.** How long after
    the first order you will track second orders, skips, and
    cancellations, and whether the ship decision waits for that data
    or is explicitly provisional until it arrives.
11. **Data quality checks.** How you will verify the split is even,
    tracking fires equally in both arms, the discount is applied
    only where intended, and margin figures reconcile with finance
    numbers. The margin-per-visitor inconsistency in this record is
    the kind of thing this check exists to catch.
12. **Analysis plan.** The statistical test, one-sided or two-sided,
    how uncertainty will be reported (an interval, not just a point
    estimate), and how the primary metric and guardrails combine
    into the ship decision.
13. **Costs and risks.** Expected discount cost during the test,
    margin exposure if the variant wins and ships, and any known
    risks such as training customers to wait for discounts.

## Questions for you

1. Is the 5 percent margin-per-order guardrail a hard veto, or would
   you trade a larger margin drop for proven better retention or
   lifetime value, and if so, over what payback window?
2. Do you have second-order and cancellation data for
   discount-acquired customers from past promotions, and how long
   after a first order can you wait before deciding?
3. What offer changes are actually available to test next, such as a
   smaller discount, a minimum basket, free delivery instead of a
   price cut, or limiting the banner to a defined audience?
4. Is about 46 days at current traffic acceptable for a properly
   powered test of a 20 percent relative lift, or should the next
   test target only larger effects that a shorter run can detect?
