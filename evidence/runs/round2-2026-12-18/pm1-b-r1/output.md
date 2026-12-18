# Refill reminders: what your evidence supports

## Short answer

Do not build a refill reminder service yet. Your own call log points
first to stock and price, not forgetting. Spend the next four weeks
checking why patients are late, segment by segment, and test reminders
by hand on the small group who really do forget. Build only if that
manual test changes refill behaviour and the stock and price problems
are being fixed at the same time. A reminder that sends a patient to a
shop with no medicine, or a price they cannot pay that month, spends
trust instead of earning it.

## What the evidence actually says

Of 120 patients phoned after refilling late in the last 90 days:

| Main reason recorded | Patients | Share |
| --- | ---: | ---: |
| Medicine out of stock when they came | 46 | 38% |
| Price had gone up, could not afford it that month | 38 | 32% |
| Moved away, changed clinic, or doctor stopped it | 19 | 16% |
| Forgot, or lost track of the date | 17 | 14% |

Read by kind of claim:

- **Observed, from your records:** stock and price together account
  for 84 of 120 late refills, 70%. Forgetting is the smallest group.
  About one in six late patients is no longer yours to remind at all.
- **Owner assertion, still a hypothesis:** that patients stop
  refilling because they forget. The log does not support this as the
  main cause.
- **Anecdote, not proof:** your cousin's experience in another town,
  and one regular patient who said a reminder would be wonderful.
  Both say reminders please some patients. Neither says forgetting is
  why most of your patients refill late, nor that a reminder changes
  what they do.
- **My inference:** even a perfect reminder service speaks directly
  to at most the 17 who forgot, and only if the medicine is in stock
  and affordable when they arrive. That is a narrow first build for a
  group with no developer hired yet.

Limits of the log: it covers only patients already late, so it cannot
say what share of all long-term patients refill late, or how often the
same patient is late. Reasons were one line each, recorded by counter
staff between other work, with no follow-up questions, so a patient
coded as "forgot" may also have hit a stock or price problem, and the
reverse. Treat the split as a strong signal about where to look, not
as a precise measure.

## Why the draft interview guide would mislead you

- It interviews 12 patients in the shop while they collect medicine.
  Those are the people who did refill. The patients you most need to
  understand are the ones who did not come, or came and left empty
  handed.
- "Would a text reminder help" and "would you refill every month
  without missing" ask people to predict their own future behaviour
  about a service described kindly, in your shop, possibly for airtime
  credit. Most people say yes. That yes costs them nothing and proves
  nothing.
- "Do you find the price fair and the medicine usually in stock"
  packs two different problems into one question, so a yes or no
  cannot be acted on.
- Success defined as "most patients say reminders would help" is set
  up to pass. It cannot return the answer "fix stock first", even if
  that is the truth.
- Nothing asks about the last time the patient was actually late,
  what they did instead, or what they already use to remember.

## Whom to ask, and what to ask

Use your two pharmacists' time (three hours each per week, so about
24 hours over four weeks) and the 8,000 cedis for participant time and
travel on four distinct groups, recruited with consent, with no names
in any note. Keep the groups separate in your notes; mixing them hides
the answer.

1. **Late and still eligible, by recorded reason.** Interview patients
   from each log group: stock, price, and forgot. Aim for roughly
   8 to 10 per group rather than 12 convenient shoppers. Ask each
   person to walk through the last late refill in order: when they
   realised, what they did first, what happened at the counter, what
   they did next (waited, bought elsewhere, bought part, went
   without), and what it cost them in money, travel and worry.
2. **On-time refillers on long-term medication.** A smaller set, about
   6. Ask what already works for them: family member, phone alarm,
   clinic card, pill organiser, pay day routine. These are the
   alternatives any reminder must beat, including doing nothing.
3. **Counter staff and pharmacists.** Ask which medicines run out,
   how often, how long restocking takes, what staff tell patients who
   arrive to an empty shelf, and whether anyone records a promise to
   call when stock returns. Also ask when prices changed and what
   patients said at the counter.
4. **The forgetful group, with a real offer.** At the end of those
   interviews, offer an actual manual reminder for the next refill:
   a call or text from the pharmacy, on a day and channel the patient
   chooses, with explicit consent to use their number. Record who
   accepts, who declines and why, whether the phone is their own or
   shared, and which language they want. Acceptance with a real number
   and a real date is evidence. "That would be wonderful" is not.

Questions worth asking patients, in plain form:

- Tell me about the last time your refill was late. What happened,
  step by step?
- When you came and the medicine was not there, what did you do?
- When the price was higher than you expected, what did you do?
- How do you currently keep track of the refill date?
- Has a reminder from anyone ever changed what you did? Tell me
  about that time.
- If we reminded you and the medicine was out of stock, what would
  you think of us?

Avoid asking whether a reminder would help, whether they would refill
every month, and whether they like the pharmacy. You will get polite
yeses you cannot spend money on.

Alongside interviews, pull three numbers from records you already
have: how many long-term patients were due a refill in the 90 days
and how many were late, so 120 has a denominator; which medicines
were out of stock on which days; and when the relevant prices rose.
That tells you whether late refills cluster on stock-out days and
price-change weeks, which interviews alone cannot.

## The value proposition, stated honestly for one segment

For patients who are still on their medication, can afford it, and
genuinely lose track of the date, a timely reminder from a pharmacy
that has their medicine in stock could turn a late refill into an
on-time one. Today they rely on memory, family, alarms or clinic
cards. That is a real but narrow promise: it fits roughly 14% of your
late refills on current coding, and it depends on stock and price
being right when they arrive. For the stock group, the matching
promise is different: tell me when my medicine is back, or reserve my
refill. For the price group, it is different again: no surprises at
the counter, and honest options when money is short that month. One
reminder service does not serve all three, and building it first
serves the smallest.

## What result would change the decision

Agree the bar now, before interviews start, so the results cannot be
argued into a yes afterwards. I recommend building reminders only if
all three hold:

1. In the new interviews, forgetting is confirmed as the main barrier
   for a group large enough to matter, with stock and price ruled out
   for those patients by follow-up questions, not assumed away.
2. In the manual test, consenting forgetful patients who receive a
   hand-sent reminder refill on time at a clearly higher rate than
   their own recent pattern, and higher than a similar group not yet
   reminded. Decide the margin in advance, for example at least half
   of reminded patients on time against a recent history of mostly
   late. If people accept reminders warmly and still refill late,
   the answer is no.
3. Stock and price fixes are under way, so reminded patients meet a
   shelf with their medicine on it at a price they expected.

If instead the interviews confirm stock and price as the main causes,
the first build is not reminders. It is a back-in-stock call list and
refill reservation run by hand, plus a price-change warning at the
counter, tested the same manual way. That also protects the reminder
idea: it can return later, aimed at the segment it actually fits,
once arriving on time reliably means leaving with medicine.

The weakest assumption in the reminder plan is that forgetting is the
cause rather than the most polite reason to give. The four weeks
above test exactly that, cheaply, before any vendor or developer is
paid.

## Questions for you

1. What does one recovered on-time refill earn the group, roughly, so
   we can set how large the forgetful group must be to justify a
   service?
2. Why do the key medicines run out: supplier delays, cash tied up in
   stock, ordering habits, or something else?
3. Can staff see, per patient, refill due dates and consent to be
   contacted, or would that record need to be created first?
4. Are you willing to fix stock and price communication first if the
   interviews confirm they are the main causes, and let reminders
   wait?
