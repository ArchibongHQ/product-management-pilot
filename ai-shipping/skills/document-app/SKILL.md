---
name: document-app
description: Document an app from what it actually does, when docs are missing, stale, or written from plans, or a new reader must run and use the app.
---

# Document app

## Purpose

Write docs a new reader can trust, from the running app and its
code, not from the plan for it. Plans describe intent. Docs must
describe behaviour. Where behaviour and intent disagree, docs
record the behaviour and flag the gap for the owner.

## When to use it

- An app ships with no docs, or docs nobody believes.
- A change lands and docs must land with it, in the same change.
- A handover needs a stranger to run, use and support the app.
- Support keeps answering questions the docs should answer.

## When not to use it

- To document features that do not exist yet. Mark planned work
  as planned, in a roadmap, never as current behaviour.
- As marketing copy. Selling pages persuade. Docs instruct.
  Mixing the two makes both untrustworthy.
- To copy builder summaries unchecked. Open the app. Run the
  journey. Then write.

## Inputs you need first

- The running app, or the exact build, with a way in.
- The brief or intent, to spot gaps, not to copy as fact.
- Who reads each doc: user, operator, or next builder.
- Known traps: setup steps that fail, settings that bite,
  errors users actually hit.
- Where docs live, and how a reader finds them from the app.

## What to write, sized to need

- Start here: what the app does, for whom, in five plain lines.
- Run it: setup, commands, settings, and how to know it worked.
  No secret values. Name where secrets live, never what they are.
- Use it: each core journey, step by step, with error paths.
- Operate it: deploy, rollback, backups, logs, common failures.
- Data notes: what is collected, stored, sent and deleted, in
  plain words a user could read without a lawyer.
- Decisions: choices that look odd and why they were made, so
  the next builder does not undo them by accident.
- Known limits: what the app does not do, stated before users
  discover it the hard way.

## Steps

1. Run the app yourself. Walk each core journey to its end,
   including a failure on purpose: bad input, no access, empty
   state. Write from what you saw.
2. Read the code paths behind each journey. Note settings,
   limits and numbers exactly as built. Numbers in docs must
   match numbers in code, or the doc names the mismatch.
3. Draft in plain language. Short sentences. Everyday words.
   Explain jargon once, in one line, where it first appears.
4. Give each instruction one action. Name the exact button,
   field or command. Vague steps fail at 2 a.m., when docs
   matter most.
5. Mark sample data as sample, in every screenshot and example.
   Never use real user data or real secrets as illustration.
6. Flag intent gaps as you find them. Docs say what is true.
   A separate gap list goes to the owner. Do not quietly
   document the intent as if it shipped.
7. Test the docs with a blind reader where you can: a fresh
   agent or person, one journey, docs only. Where they stall,
   the doc is wrong. Fix the doc, not the reader.
8. Land docs with the change they describe. A behaviour change
   without its doc change is an unfinished change.
9. Date the docs and name the build they describe. Undated docs
   rot in silence. Dated docs invite a check.

## Severity for doc defects

- Critical: docs expose a secret, or instruct an unsafe or
  irreversible step as routine.
- High: a core journey cannot be completed from the docs, or
  setup fails as written.
- Medium: wrong numbers, missing error paths, stale behaviour.
- Low: unclear wording a reader can still act on.
- Note: a gap worth filling when that area next changes.

## Output shape

- Docs written or updated, each with reader and build named.
- Journeys walked, and how: run, read, or both.
- Intent gaps found, ranked by user harm.
- Blind reader result, where one ran, with stalls fixed.
- What remains undocumented, and why.

## Quality bar

A new reader completes a core journey using docs alone, without
asking the builder, and ends knowing what the app does not do.
If a step needs knowledge only the builder holds, the doc fails,
however polished the prose.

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

- Writing from the brief while the build drifted.
- Documenting the happy path and skipping errors users hit daily.
- Screenshots from an old build with new captions.
- Burying limits at the end. Limits shape decisions. Put them
  where the decision happens.
- Letting docs promise support, refunds or timelines nobody
  agreed. Commitments in docs bind like commitments anywhere.

## Stop and ask the owner

Stop if documenting a journey needs a one-time code, a payment or
an irreversible step. Stop if behaviour contradicts intent on
money, access or data. Record the truth, flag the gap, and let
the owner decide which one changes.
