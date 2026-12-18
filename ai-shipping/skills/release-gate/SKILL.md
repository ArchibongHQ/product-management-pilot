---
name: release-gate
description: Run the owner go or no-go release decision on evidence, when a build is ready to promote, paying users are next, or a release needs a signed call.
---

# Release gate

## Purpose

Turn release readiness into one signed decision. The owner says go
or no-go, on evidence for every precondition, before promotion.
After promotion, the team proves the reviewed build is the build
now serving. Merged is not live. Deployed is not serving. Each
state gets its own proof.

## When to use it

- A build is ready to promote to real or paying users.
- A change touches money, access, data or user messages.
- The owner asks for a clear ready or not ready call.

## When not to use it

- For work still changing. Freeze the build, then gate it.
- As a formality after promotion. A gate after the fact records
  regret. It prevents nothing.
- To transfer the decision to the agent. The agent assembles
  evidence and recommends. The owner signs.

## Inputs: preconditions, each with evidence

- Intent check done: build matches brief, gaps listed.
- Fresh review rounds clean: nothing new above low in the final
  round, no high or critical open. Skips only for wording, label
  or link changes, each with owner agreement on record.
- Tests landed with the change and ran green on this build.
  Fixes carry tests that failed before them.
- Docs landed with the change and describe current behaviour.
- Known issues listed by severity, with workarounds.
- Secrets checked: none in code, chat, logs or artifacts.
  Production keys apart from development, and no development
  run can read them.
- Rollback written, with a trigger named in advance, and tested
  or honestly marked untested.
- User impact stated: who sees change, what they must do, what
  support should expect.
- Legal and policy pages current where the release changes what
  is collected, sent or charged. Drafts labelled as drafts.

A precondition without evidence is not met. It is unproven, which
at a gate means not met until proven.

## Steps

1. Freeze the build and name it in every line of the gate record.
2. Gather the artifact set. Check each precondition against
   evidence a second person can open.
3. Mark each precondition met, not met, or waived by the owner.
   A waiver names the risk, the reason and the date. Waivers are
   decisions, not erasures. The finding stays on record.
4. State the recommendation: go, no-go, or go with named risks.
   Give the strongest argument against your own recommendation.
5. Put the decision to the owner in plain words, with the cost
   of waiting beside the cost of shipping. Wait for the answer.
6. Record the signed decision: who, when, which build, any
   conditions. No signature, no promotion.
7. Promote exactly the signed build. Any change after signing
   voids the gate for the parts it touches. Re-gate those parts.
8. Prove serving: open the live surface, check the build marker
   or version, run one core journey end to end, and confirm
   errors and logs look sane.
9. Watch the named rollback trigger for the agreed window.
   Report serving proof and watch result to the owner.

## Severity at the gate

- Critical open finding: no-go, unless the owner signs a waiver
  that names the harm in plain words. Recommend no-go plainly.
- High open finding: no-go by default. Waiver needs a workaround
  users can actually use.
- Medium open: go possible with the risk named and owned.
- Low open: go, with the list on record.
- Unproven precondition: treat as not met, at the severity of
  the harm it guards against.

## Output shape

- Recommendation first, in one sentence.
- Build named, preconditions tabled with evidence pointers.
- Open findings by severity, waivers with reasons.
- The exact decision asked, and the signed result.
- After promotion: serving proof, journey result, watch result.
- What remains unproven, stated without softening.

## Quality bar

The gate record lets a stranger reconstruct the decision months
later: which build, what evidence, what risks, who signed, and
what proof showed it serving. If the record needs memory to make
sense, it fails its only job.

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

- Signing on a summary while evidence sits unread.
- Promoting a newer build under an older signature.
- Calling a deploy log proof of serving. Logs say a step ran.
  The live surface says what users get.
- Waiving the same precondition every release until waiver means
  normal. Repeated waivers are a defect in the process. Name it.
- Letting a launch date sign the gate. Dates inform the call.
  They never make it.

## Stop and ask the owner

Stop for the signature itself. Stop for any one-time code, payment
or irreversible step in promotion. Stop if serving proof fails:
roll back on the named trigger, or get a fresh owner call with
the facts. Never improvise past a failed proof.
