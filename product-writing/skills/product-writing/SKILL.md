---
name: product-writing
description: Write product briefs, decision records, release notes, stakeholder updates, and support replies from a fact ledger, in the user voice, checked against source. Not for marketing copy.
---

# Product writing

## Purpose

Write product documents that keep every fact exact, in the voice of the person or team sending them.
Briefs, decision records, release notes, stakeholder updates, and support replies carry commitments other people act on.
The method is simple: build a fact ledger from the source, write from the ledger in the user voice, then check the draft against the source and the voice.

No house style is imposed. This skill carries no preferred tone, spelling, punctuation habit or sentence shape of its own.
Where this file gives a default, the user sample, style guide and chosen profile override it.

## When to use it

- A product brief must state the problem, audience, and scope.
- A decision needs a record: options, choice, reason, owner, date.
- Release notes must say what changed, for whom, and what to do.
- Stakeholders need an update with dates, numbers, and next steps.
- A support reply must answer from known facts, not hopeful ones.

## When not to use it

- Marketing or sales copy, where persuasion leads.
- General rewriting for style with no facts at stake.
- Legal text. Drafts for legal review are labelled as drafts, and a qualified reviewer decides. This skill is not legal advice.
- The source does not exist yet and the ledger cannot support
  any sendable draft at all. Interview first in that case only.
  Otherwise draft with stated assumptions, below.

## Voice: the user leads

Collect voice before drafting, in this order of authority:

1. The user style guide, if one exists. It wins over every default here.
2. A voice sample the user supplies: a past update, brief or reply they were happy with. Match its sentence length, word choice, punctuation, openings, sign-off, formality and spelling variant.
3. The chosen style profile, below.
4. Plain, short, direct sentences as the fallback when nothing else exists. Say that fallback was used, so the user can replace it.

Do not ask the owner to pick a sample, guide or profile. Use what the record holds. If it holds none, pick the profile mapped to the audience, or the plain profile when none is mapped, state which one shaped the draft, and write. The owner can swap it in one line.
Never correct a user habit that carries their voice, such as a favourite phrase, a spelling variant, or a punctuation pattern their readers know, unless it changes meaning or breaks their own guide.
Facts and commitments are never bent to fit voice. If voice and fact conflict, fact wins and the conflict is flagged.

### Style profiles

Profiles are starting points the user configures, not rules. Four ship as defaults:

| Profile | Reads like | Typical use |
| --- | --- | --- |
| formal | Full sentences, titles and dates spelled out, no contractions unless the guide allows them | Board updates, decision records, regulated industries |
| plain | Short sentences, everyday words, jargon explained once | Stakeholder updates, release notes, support replies |
| technical | Precise terms kept, numbers with units and conditions, caveats beside claims | Engineering-facing briefs, incident updates |
| brand | The user brand voice from their guide or samples, warmth and phrasing as supplied | Customer-facing notes and replies |

A user may rename, edit, merge or delete profiles, and add their own, for example one per audience or language.
Profiles and any style guide live in the user repository, for example under a docs or config folder the user chooses, so the whole team shares one source and updates travel with the product.
This skill reads that config at the start of a run. It never writes config back without the user approving the change.
If two profiles could fit, use the profile mapped to the document audience, or the plain profile when none is mapped, and state the choice. Do not ask.

### Voice check

After the fact check, run a voice check:

- Sentence length and rhythm close to the sample, not metronome even.
- Openings and sign-off in the user pattern.
- Spelling variant, date format, currency format and units as the user writes them.
- Words the guide bans are absent. Words the guide prefers are used.
- Nothing sounds like a template the user would not send.

Show the user which sample, guide or profile shaped the draft, in one line with the draft.

## The fact ledger

Before drafting, list every fact the document may use:

- Facts: what is true, with the source beside each one.
- Numbers: values, units, dates, and what they were measured on.
- Commitments: who promised what, to whom, by when.
- Caveats: limits, conditions, and things not yet true.
- Unknowns: what nobody has confirmed, marked as unknown.

Each ledger line points to its source: a file, a ticket, a message, a measurement, or the owner words.
A fact with no source does not enter the ledger as a fact. It becomes a stated assumption applied in the draft and listed after the divider, or it stays out. It becomes a stop-and-ask only when it would change a commitment, number or date in the document.

## Hard rules

- Nothing invented. No fact, number, date, name, or quote appears in the draft unless it sits in the ledger.
- No commitment strengthened. "We aim to" never becomes "we will". "Some users" never becomes "users". Dates keep their hedges.
- No caveat dropped. If the source limits a claim, the draft carries the limit in the same breath as the claim.
- No silent rounding. Numbers keep the precision the source gave, in the user number and currency format.
- Secrets never go in a document. Name where a secret lives, never its value. Codes and passwords stay out entirely.
- Voice never overrides fact, commitment strength, or a caveat.

## Interview only when no draft is possible

Draft first, with stated assumptions, whenever the ledger can
support any sendable draft at all. A missing fact is handled by
an assumption applied in the draft and listed once after the
divider, at most three, never by a question inside the document
and never by an interview before writing.

Interview before writing only when the ledger cannot support any
sendable draft at all, for example when no source names the
reader, the commitment, or what changed. Even then, batch at
most three questions in one list, each naming the decision it
changes and the default applied if the owner stays silent:

- Ask about the missing fact, not about wording.
- Offer options with a recommendation when a choice is open.
- Ask who owns each commitment and each date, only where the
  answer changes what the document promises.

Voice is never an interview topic. Pick the mapped or plain
profile and state it, as above.

## Steps

1. Name the document type, reader, and the action it should cause.
2. Load voice: style guide, sample, then profile from the user repository config.
3. Gather source material. Build the fact ledger from it.
4. Draft with stated assumptions on gaps. Interview only when
   the ledger cannot support any sendable draft at all.
5. Draft from the ledger only, in the loaded voice.
6. Check the draft line by line against the ledger and source.
7. Hunt the three failures: invented, strengthened, caveat dropped.
8. Run the voice check against the sample, guide or profile.
9. Read aloud. Fix any sentence you stumble on.
10. Show the owner the sendable draft first, assumptions after
    the divider, and name the voice source used.
11. Send or publish only after the owner approves commitments.

## Shapes by document type

Shapes are defaults. A user template or style guide replaces any shape.

### Product brief

Problem, audience, evidence, scope in, scope out, success measure, open decisions with recommendations.

### Decision record

Context, options considered, decision, reason, consequences, owner, date. One decision per record.

### Release notes

What changed, who it affects, what to do differently, known limits. Written for users, not for the build log.

### Stakeholder update

State first: done, running, pending, blocked. Then numbers, dates, risks, and decisions needed. Keep recorded, built, merged, live, and proven separate.

### Support reply

Answer the question asked. State what is known, what is being checked, and when the next update comes. Promise only what the ledger supports.

## Output shape: sendable first, apparatus after

The document the reader receives comes first, complete and
sendable as written, with nothing in it that exists only to prove
the method. A stakeholder update buried under its own fact ledger
has failed, however faithful it is.

After the document, under a clear divider the owner can delete
in one cut, the checking apparatus:

- Assumptions applied, at most three: each missing material
  fact listed once, phrased as the stated assumption the draft
  already uses, not as a question. The sendable document itself
  carries zero owner questions. Run
  tools/check_ship_report.py --writing-package on the package
  where the tools are installed; it enforces this cap.
- Commitments list: each promise, owner, and date, for sign-off.
- Fact ledger, compact: one line per fact with its source, kept
  with the draft for audit. Never repeat the document fact by
  fact at greater length than the document itself.
- Voice source used, in one line. Anything deliberately left
  out, with the reason.

## Quality bar

- Every claim traces to a ledger line with a source.
- Commitments read at the strength the source gave them.
- Caveats travel with their claims.
- The draft sounds like the user on a good day, per their sample or guide.
- A reader knows what to do next, or that nothing is needed.
- The owner can approve it without re-checking every number, because the check already ran and its result is shown.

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

- Polishing a draft until a hedge quietly disappears.
- Copying a number from an older document without rechecking.
- Writing "users love it" from one happy message.
- Release notes that list internal work users cannot see, while hiding the one change that breaks their habit.
- Support replies that promise a fix date nobody approved.
- Decision records written to justify, hiding options rejected and the reasons they lost.
- Flattening every document into one neutral tone the user never chose.
- Copying a sample quirk into a formal record where the guide forbids it.

## Stop and ask

Stop and ask the owner only when:

- A missing fact would change a commitment, number or date in
  the document. Any other missing fact becomes a stated
  assumption after the divider, at most three.
- Two sources disagree on a number, date, or commitment the
  document must state.
- The draft would promise spend, a date, or a feature unapproved.
- Sending needs a payment, a one-time code, or an irreversible step. Those pause for the owner, always.

Voice is never a stop-and-ask. Pick the mapped or plain profile,
state it with the draft, and let the owner swap it in one line.
