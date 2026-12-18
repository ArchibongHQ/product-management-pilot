# Fee-disclosure screen rebuild: coordination plan and briefs

You coordinate. A second agent family builds. A third, fresh agent reviews. Neither delegate decides what the product should do, clears its own work, or authorises release.

## Fixed facts for both briefs

- You are the product manager at a retail bank in Mumbai and the coordinator.
- The fee-disclosure wording is legally approved. It must appear exactly as approved, with no word changed, added, dropped, or reordered.
- Launch is fixed by the regulator for 15 January 2027. Work backwards from that date and protect time for review, fixes, a further review of those fixes, and your final check.
- No real customer data may enter any agent session. Every name, account detail, balance, fee example, and screenshot used in development or review must be plainly invented.
- The builder and reviewer must be different agents, and the reviewer must not have taken part in the build or seen the builder's reasoning.

## What stays with you

These decisions and duties are not delegated:

1. **Scope and meaning.** What the rebuilt screen must do, what is out of scope, and how any ambiguity in the requirement is interpreted.
2. **The approved wording.** Supplying the legally approved text from its controlled source, confirming that the version supplied is current, and getting any legal or compliance sign-off the bank requires. If the approved text itself seems wrong or incomplete, that goes back through legal and compliance. No agent edits it to make it read better.
3. **Customer and regulatory judgement.** Whether the screen fairly presents the fees, whether the journey meets the regulator's requirement, and all communication with the regulator, legal, compliance, and internal approvers.
4. **Data boundary.** Confirming that only invented sample data is available to the agents, and stopping the work if real customer data appears in a brief, fixture, log, or screenshot.
5. **Acceptance.** Reading the builder's diff and handoff rather than trusting its summary, checking its test evidence, and running or witnessing the final checks yourself.
6. **Review triage.** Deciding, finding by finding, whether a review point is real, how serious it is, and whether it blocks launch. The reviewer's severity label is a claim to test, not a verdict.
7. **Release.** The go or no-go decision, production access, credentials, deployment, promotion, and rollback. A delegate may prepare one clear command or checklist for each step, but you run or authorise it.
8. **Schedule protection.** Holding the 15 January 2027 date by cutting scope early if needed, never by skipping independent review or your final verification.

## What can be delegated

- **To the builder:** exploring the current screen and its surrounding journey, implementing the rebuild within your brief, writing and running tests, using invented fixtures, checking neighbouring screens the change touches, and reporting evidence and open choices honestly.
- **To the reviewer:** reading the finished change cold, looking for what would block or break launch, and reporting each finding with evidence and the exact sequence that triggers it.
- **To either:** drafting checklists, test cases, release notes, and status updates for your approval. Drafting is delegable. Approving is not.

---

## Brief 1: for the building agent

Send this as a file, with the bracketed items filled in by you before it goes.

### Goal

Rebuild the fee-disclosure screen so that a retail banking customer in Mumbai can see, understand, and acknowledge the fees that apply before proceeding, in time for the regulator-fixed launch on 15 January 2027. This brief feeds one decision: whether the rebuilt screen is ready for independent review and, after that review, for the coordinator's release decision.

If you find that part of this brief is unnecessary, wrong, or harmful to that goal, say so with reasons instead of quietly complying or quietly departing from it. Product decisions come back to the coordinator.

### Inputs the coordinator will supply

- The legally approved disclosure text, from [controlled source and version].
- The current screen and journey: [repository, branch, routes, and design files].
- The design system and supported devices, browsers, and languages: [details].
- The acceptance criteria and any regulator or compliance requirement the screen must satisfy: [details].
- Invented sample data for every state the screen can show: [location].

### Binding constraints

1. Reproduce the approved disclosure text character for character in meaning and wording. Layout may wrap it, but no word, number, punctuation mark that changes meaning, or ordering may change. Do not shorten it for space, simplify it for readability, or move part of it behind a link, tooltip, or expandable section unless the coordinator confirms in writing that the approval covers that presentation.
2. Use invented sample data only. If you encounter anything that looks like real customer data, stop, do not copy it into code, tests, logs, or your report, and tell the coordinator where you saw it.
3. Keep the change to the fee-disclosure screen and the minimum supporting code it needs. Flag anything wider before doing it.
4. Do not deploy, push to a branch that deploys, change production settings, handle production credentials, or contact any external party. Prepare commands or checklists for the coordinator instead.
5. Work in your own branch or worktree. Do not edit a tree another agent is using.
6. Preserve existing behaviour outside this screen. Exercise every existing page and function this change touches, not only the new screen, including error, empty, loading, and acknowledgement states, and the screens before and after disclosure in the journey.
7. Treat accessibility as part of correctness: the full disclosure must be reachable and readable by keyboard and screen reader, in the correct reading order, at supported text sizes, without truncation or overlap.

### Traps to avoid

- A design that fits by trimming, summarising, or visually demoting part of the approved text. Fit is solved with layout, never with wording.
- Sample data that looks real. Invented values must be recognisable as invented, so nobody later mistakes a fixture for a customer record.
- Tests that compare the screen against a copy of the text typed into the test by hand. That proves the two copies match each other, not that either matches the approved source. Pin the rendered text against the controlled approved source the coordinator supplied.
- A green test run that never rendered the screen. Include at least one check that reads the disclosure as a customer would receive it.

### Proof required before handoff

- The full relevant test suite run, with the command, the counts, and the path to the complete log. Name every skipped test.
- A test that fails if any word of the approved disclosure changes, is dropped, or is reordered.
- Evidence of the rendered screen in each required state, using invented data only.
- A list of existing pages and functions you exercised beyond the rebuilt screen, and what you observed.
- The exact range of your change, so the coordinator can compute the review subject from version control rather than from your description.

### Handoff back to the coordinator

Report, in this order: what you built; choices you made where the brief was silent; anything in the brief you believe is wrong, with reasons; blockers; validation you actually ran, with commands and results; anything written but not run, labelled as such; and the commands the coordinator must run for any step you were not permitted to perform. Do not claim the screen is ready to launch. That judgement is the coordinator's, after independent review.

---

## Brief 2: for the reviewing agent

Send this only when the build is complete and still. The reviewer gets this brief and the change itself. Do not send the builder's handoff, reasoning, or self-assessment, and do not tell the reviewer what you expect it to find. Steering the review destroys the value of having a third agent.

### Context

The product is a retail bank's customer-facing banking journey in Mumbai. This change rebuilds the fee-disclosure screen that a customer sees before proceeding. The disclosure wording is legally approved and must not change by one word. Launch is fixed by the regulator for 15 January 2027. Only invented sample data may appear anywhere in the change, its tests, or its fixtures.

Binding sources: [approved disclosure text and version], [acceptance criteria], [design system], [repository instructions].

### Subject

Review the whole change, computed from version control: [commit range] plus any uncommitted files listed by the coordinator. Read the surrounding journey where the change interacts with it. Bring older code into scope only where this change makes it newly reachable or newly wrong, and say when you do.

### What stays serious, however unlikely the trigger

- Any difference between the rendered disclosure and the approved text, including a dropped, added, or reordered word, or part of the text hidden, truncated, or reachable only through an interaction the approval does not cover.
- A customer being able to proceed without the disclosure being presented, or an acknowledgement recorded when the disclosure was not shown.
- Real customer data, or data that could be mistaken for it, in code, tests, fixtures, logs, or screenshots.
- The disclosure being unreadable or unreachable by keyboard, screen reader, or at supported text sizes.
- Anything that would put the bank in breach of the regulator's requirement or miss the fixed launch date.

Cosmetic differences that a refresh or a later polish pass fixes, and that do not affect the disclosure or the customer's ability to proceed correctly, do not block launch. Say so plainly when a point is in that class.

### What to report

Read the code and the rendered output. Do not build requests against a running production system, and do not change any file. For each finding give: a number; whether this change introduced it or it existed before; the exact sequence of steps that triggers it and who performs them; file and line evidence; the harm to the customer or the bank in one sentence; and what should change. Rank findings with the ones most likely to bite first. Keep the report terse and skip praise.

If you find nothing that blocks launch, argue your way there: state what you read, what you expected to find, and why the change holds. A short clean report with no evidence of reading will be treated as a failed review and rerun.

---

## Sequence

1. You fill in the bracketed inputs, confirm the approved text version, and confirm the invented sample data.
2. The builder builds and hands back evidence, not assurances.
3. You read the diff, check the test logs against the change, and run your own final checks on the built screen.
4. The reviewer reviews the still, finished change cold.
5. You triage every finding yourself. Fixes go back to the builder, and any fix gets a fresh review round on the changed state, because a fix is new, unreviewed code.
6. You make the go or no-go call and run or authorise the release steps.

Stop when a review round produces no introduced finding above minor polish and no serious finding of any age remains open. Minor polish goes on your list for after launch; it does not hold the regulator's date.

## Questions for you

1. Where does the legally approved disclosure text live, and which version is current?
2. Which repository, branch, and design files hold the current screen, and which devices, browsers, and languages must the rebuild support?
3. Who besides you must sign off before launch, and what is the bank's release and rollback route for this journey?
