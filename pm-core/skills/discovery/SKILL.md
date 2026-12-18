---
name: discovery
description: Plans user interviews and logs evidence for a product decision, stating what would change it. Use before building. Not for competitor research or building.
---

# Discovery

## Purpose

Find out whether a problem is real, for whom, and how strongly
before anyone builds a solution. The output is an evidence log
tied to one decision, plus a plain statement of what result
would change that decision. Opinions collected politely are not
evidence.

## When to use

- A product or feature idea rests on an untested belief about users.
- The team argues from anecdotes and nobody can cite a source.
- A decision is expensive to reverse and the evidence is thin.
- Users ask for a feature and the job behind the request is unclear.

## When not to use

- Researching rivals, substitutes, prices, or gaps. Use
  competitor-analysis.
- Choosing which audience to serve first. Use market-segments,
  then beachhead-segment.
- Building or prototyping the solution. Discovery ends at a
  decision and the smallest next test.
- Measuring a live product. Use metrics and experiments.

## Inputs

- The decision this discovery must inform, in one sentence.
- The belief being tested and who holds it.
- Who to talk to: role, situation, and how they solve this today.
- Access to real users, or an honest note that access is missing.
- Existing evidence: support tickets, sales notes, usage data,
  prior interviews. Each item keeps its source and date.

## Steps

1. Write the decision first. Name the options, who decides, and
   the date the decision is needed. Discovery with no decision
   attached becomes trivia.
2. State the belief as a claim that could be wrong. Write what
   would change the decision before any interview: for example,
   if fewer than half of the people interviewed hit this problem
   monthly, the feature drops. The owner agrees this line up
   front, while it is still cheap to be honest.
3. Recruit for behaviour, not enthusiasm. Prefer people who hit
   the problem recently and already pay, in money or effort, to
   work around it. Friends, fans, and colleagues are a biased
   sample. Say so when they are all you have.
4. Plan the interview around the past, not the future. Ask what
   happened last time, what they tried, what it cost, and what
   they did next. Never pitch the idea, never ask if they would
   use it, and never ask what they would pay for a thing that
   does not exist. Detail: references/interview-guide.md.
5. Log evidence as you go, one row per claim: the claim, who
   said or did it, source, date, and kind. Kinds are observed
   fact, owner call, inference, and unsupported assumption. A
   quote is evidence of what one person said. It is not proof
   about a market.
6. Separate the problem from the requested solution. Record the
   job, the trigger, and the current workaround before recording
   any feature request. Feature requests are clues, not orders.
7. Stop when new interviews stop changing the picture, or when
   the agreed decision date arrives. More interviews past that
   point are delay dressed as rigour.
8. Close with a recommendation, the evidence for and against,
   the weakest assumption left standing, and the smallest test
   that would settle it. If the evidence says stop, say stop.

## Output shape

- The decision, the options, and the line that would change it.
- Interview plan: who, how many, how recruited, bias noted.
- Evidence log: claim, source, date, kind.
- Problem summary: job, trigger, current workaround, cost today.
- Recommendation, evidence against it, weakest assumption.
- Smallest next test, or a plain stop.

## Quality bar

- Every claim traces to a named source and date, or is labelled
  inference or assumption.
- At least one finding could have embarrassed the idea. If none
  could, the questions were leading.
- The sample is described honestly, including who was missing.
- A reader can point at the exact claim they dispute.

## Owner effort: ask less, decide more

The owner's attention is the scarcest input. Spend it only where
it changes the outcome:

- Never ask what the supplied files, records or earlier answers
  already answer. Read first, ask after.
- Where the cost of being wrong is low and reversible, decide,
  state the default you applied, and move on. Silence then means
  agreement, the default is acted on, and the owner can reverse
  it in one line. Never re-ask a default already applied.
- Batch the questions that remain into one list at the very end,
  after the decision or document, never interleaved: at most
  three per report or document package. Each question names the
  decision it changes and the default that applies if the owner
  stays silent.
- A question with no decision riding on it is not a question.
  It is a note. Write it as one.

## Traps

- Asking people to predict their own future behaviour.
- Pitching during the interview, then logging praise as demand.
- Counting feature requests instead of studying the job.
- Interviewing only happy current users about a growth problem.
- Treating one vivid quote as a market size.
- Running discovery to delay a decision already made.

## Stop and ask rules

- Stop when the owner cannot name the decision. Ask for it, or
  recommend the smallest decision worth informing.
- Stop when reaching users needs sign-in, payment, or personal
  data you have no right to use. Hand that step to the owner.
- Ask before recording anyone, and store notes where the owner
  controls them. Names stay out of shared summaries by default.
- If evidence crosses the agreed line against the idea, report
  it plainly. Do not move the line after seeing results.
