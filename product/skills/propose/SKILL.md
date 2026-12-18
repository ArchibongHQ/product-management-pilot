---
name: propose
description: Turns an idea or change request into one decision artifact with research, a jobs map, clickable key journeys on sample data, and open decisions.
---

# Propose

## Purpose

Produce one artifact the owner can decide from. It holds the
research, the jobs the product does for people, clickable key
journeys on clearly labelled sample data, and every open decision
with a recommendation. The owner decides on what they can see.
They never review code line by line to approve a direction.

## When to use

- A new product, feature, or change large enough to argue about.
- An idea with thin evidence that needs research before questions.
- A direction change, a pricing change, or a new audience.
- Evidence arrived that could overturn an earlier decision.

## When not to use

- Small, clear work: a bug fix, a wording change, a known task.
  Build it through the normal path.
- Pure rival research with no decision attached. Use
  competitor-analysis.
- The decision is already made and recorded. Build to it.

## Inputs

- The idea or change, in the owner's words.
- Who it is for, if known. A narrow audience beats a broad one.
- Constraints: money, time, platform, legal limits, must-keep parts.
- Existing evidence: user words, data, prior proposals, decisions.
- Access to research sources. If a source needs sign-in, a code,
  or payment, pause and hand that step to the owner.

## Steps

1. Restate the idea in one sentence: the offering, the defined
   audience, the problem, and the approach that makes it different.
   If you cannot write that sentence, the idea is not clear yet.
   Say which part is missing and research that part first.
2. Research before questions. Look for how the audience solves
   this today, what rivals offer, what it costs, and where people
   complain. Prefer primary sources: product pages, pricing pages,
   help docs, reviews, and direct user words. Cross-check any
   claim the decision rests on against a second source.
3. Mark every claim by kind, with source and date:
   - Observed fact: checked in a named source on a named date.
   - Owner call: the owner's stated choice or constraint.
   - Inference: your reasoning from facts. Show the facts under it.
   - Unsupported assumption: believed, not checked. Name the check
     that would settle it and what it costs to run.
   Never present an inference or assumption as a fact. If a number
   cannot be sourced, write not publicly available.
4. Map the jobs. For the main audience, list the job they hire
   this product to do, the situation that triggers it, what done
   looks like, and what they use today instead. Keep it to the
   jobs the proposal actually serves. Cut decorative jobs.
5. Build clickable key journeys. Cover the few paths that decide
   whether this works: first arrival, the core job done end to
   end, and the moment of payment or commitment where one exists.
   Use sample data, labelled as sample on every screen. No real
   user data, no invented testimonials, no fake proof. Screens
   must click through, not sit as static pictures.
6. Write the open decisions. Each decision gets the options, the
   trade-off in plain words, your recommendation, and what would
   change your mind. Batch them so the owner can approve in one
   pass. Decisions the owner already made stay closed.
7. Name the weakest assumption: the one belief that, if wrong,
   changes the recommendation. Say how and when it gets tested,
   and what result would kill or shrink the proposal.
8. Close with scope: what version one includes, what it leaves
   out on purpose, and the smallest test that earns the next step.

## Output shape

One artifact, in this order:

- The one-sentence definition and the recommendation up front.
- Research summary, claims marked by kind with source and date.
- Jobs map: audience, job, trigger, done, current alternative.
- Clickable key journeys on labelled sample data.
- Open decisions, each with options and a recommendation.
- Weakest assumption and the test that settles it.
- Scope in, scope out, smallest next test.

## Quality bar

- A reader can disagree with the recommendation and point at the
  exact claim they dispute.
- Every number traces to a source and date, or is labelled sample
  or assumption.
- Journeys work when clicked, on a phone-sized screen too.
- The proposal argues against itself once, fairly, before closing.
- Nothing in it needs the owner to read code to decide.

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

- Asking the owner twenty questions research could answer.
- Sample data that looks like real proof. Label it, every screen.
- A jobs map written from features instead of people's situations.
- Recommendations with no stated cost of being wrong.
- Scope that quietly includes the whole roadmap.
- Copying a rival's claims as facts about the market.

## Stop and ask rules

- Stop when research shows the problem is already solved well for
  this audience at a price they accept. Report that plainly and
  recommend a smaller wedge or no build.
- Stop when a decision spends serious money, signs the owner up
  to a contract, or makes a public promise. That call is theirs.
- Never ask for secrets or one-time codes. Pause for sign-in,
  codes, and payments, and hand them to the owner.
- If research access is blocked, say what you could not check and
  mark every affected claim as an assumption.
