# Fee-disclosure screen rebuild: delegation briefs

You coordinate. A second agent builds. A third agent reviews. Neither agent decides policy, law, launch, or customer impact. Those stay with you.

## Fixed facts for both briefs

- The fee disclosure text is legally approved and must not change by one word. This includes spelling, punctuation, numbers, order, and line breaks where they affect meaning. If the approved text does not fit the new screen, stop and escalate. Do not shorten, rephrase, summarise, or move part of it behind a link or tooltip without your written approval.
- The launch date is fixed by a regulator: 15 January 2027. Work backwards from that date. Any risk to that date is escalated the same day it is found, with options and a recommendation.
- No real customer data may enter any agent session. No names, account numbers, balances, transaction histories, screenshots with real data, logs with identifiers, or copied support cases. Sample data must be clearly invented, for example "Sample Customer A" with round, fake amounts, and labelled as sample data in the build and in every screenshot or test fixture.
- You are the coordinator and product manager. The builder does not take instructions from the reviewer, and the reviewer does not rewrite the build. Both report to you.

## Brief 1: Builder agent

### Objective
Rebuild the fee-disclosure screen so a retail banking customer in Mumbai can read, understand, and act on the approved disclosure before confirming, on the devices and languages you specify, ready for launch on 15 January 2027.

### Inputs you will supply before work starts
Do not start the builder until these are attached or linked in the brief:
1. The legally approved disclosure text, as a locked source file, with version and approval reference.
2. The current screen, with invented sample data only, and a note on what is wrong with it.
3. The exact point in the journey where the screen appears, what the customer has just done, and what happens on confirm, back, and cancel.
4. Supported devices, screen sizes, app or web versions, and languages.
5. Design system, brand rules, and accessibility standard to follow.
6. Fee types and invented sample values to show, including edge cases such as zero fee, maximum fee, and fee plus tax if applicable.
7. Acceptance criteria and the date for a first reviewable build.

### What the builder may decide alone
- Layout, spacing, and component choices inside the supplied design system, provided the approved text is unchanged and fully readable.
- How to structure code, name components, and organise tests.
- Invented sample data, provided it is clearly fake and covers the edge cases you listed.
- Minor copy outside the approved disclosure, such as button labels already in the design system, flagged in the handover for your approval.

### What the builder must not decide
- Any change to the approved disclosure text, its order, prominence, or whether part of it can be hidden, collapsed, or shown later.
- Which fees are disclosed, how a fee is calculated, rounding, tax treatment, or what counts as the total cost to the customer.
- Whether consent, acknowledgement, scrolling, or a tick box is required, and what is recorded as proof.
- Launch scope, launch date, rollout, or whether a defect is acceptable to ship.
- Use of any real customer data, production access, or production credentials.

### Deliverables
1. Working build in a test environment, using invented sample data only.
2. Screenshots or a short recording for each supported device size and language, with sample data visible.
3. A text fidelity check: a character by character comparison showing the rendered disclosure matches the approved source exactly.
4. Test results covering confirm, back, cancel, empty or zero fee, maximum fee, small screen, large text or zoom, screen reader order, and slow or failed loading.
5. A handover note listing: what changed from the current screen, every assumption made, every open question, known defects, and anything that could risk 15 January 2027.

### Stop and escalate if
- The approved text cannot fit or cannot be read clearly on a supported device.
- A fee, tax, or total does not reconcile with the sample values supplied.
- The journey requires a legal, compliance, or policy choice not covered in the brief.
- Real customer data would be needed to reproduce a problem. Reproduce it with invented data or stop.

## Brief 2: Reviewer agent

### Objective
Independently check the builder's work against this brief and the approved source text. Find defects and risks. Do not rebuild the screen and do not approve launch.

### Inputs you will supply before review starts
1. The same locked approved disclosure text given to the builder.
2. The builder's build, screenshots, text fidelity check, test results, and handover note.
3. The acceptance criteria, supported devices and languages, and accessibility standard.
4. The list of decisions you retained, so the reviewer flags any place the builder decided them anyway.

### Review checklist
1. Text fidelity: compare rendered text to the approved source word by word. Report any difference, however small, as a blocking defect.
2. Visibility: is the full disclosure readable before confirm, without hidden steps, low contrast, truncation, or overlap, on every supported size and language?
3. Numbers: do sample fees, tax, and totals add up, use the right currency and format, and match the values supplied?
4. Journey: do confirm, back, and cancel behave as specified, with no dead end and no accidental confirmation?
5. Accessibility: reading order, labels, focus order, touch target size, contrast, and large text behaviour.
6. Data safety: confirm no real customer data appears in the build, fixtures, screenshots, logs, or handover. Flag anything that looks real, even if unsure.
7. Assumptions: list every assumption the builder made that you did not approve, and state the risk if it is wrong.
8. Launch risk: state plainly whether anything found puts 15 January 2027 at risk, and what the smallest safe fix would be.

### Output format
A single report to you, grouped as:
- Blocking defects: must fix before launch, each with evidence, device or language affected, and the exact difference or failure.
- Non-blocking defects: should fix, with impact.
- Questions for you: choices only you, legal, or compliance can make.
- What was checked and passed, so silence is not mistaken for coverage.

The reviewer must not edit the build, change the approved text to make it fit, or mark its own findings as resolved. Fixes go back to the builder through you, then the reviewer rechecks only the changed areas plus text fidelity in full.

## What stays with you, and what can be delegated

### Stays with you as coordinator
- Owning the brief, the acceptance criteria, and the final go or no-go recommendation for 15 January 2027.
- Supplying and version controlling the legally approved text, and getting legal or compliance approval for any change to it, its placement, or its prominence.
- Deciding which fees are disclosed, how totals and tax are shown, and what acknowledgement or consent is required and recorded.
- Deciding scope cuts if time runs short, and escalating early to legal, compliance, engineering, and your manager if the regulator date is at risk.
- Approving all customer facing copy outside the approved text, and all languages and translations.
- Enforcing the no real customer data rule, checking sample data is clearly invented, and stopping work if it is breached.
- Resolving disagreements between builder and reviewer, accepting or rejecting defects, and signing off the final build.
- Communicating with stakeholders, the regulator contact if any, support, and operations about launch readiness and customer impact.

### Can be delegated to the builder
- Building the screen to the brief, inside the design system.
- Layout and component choices that do not change approved text or meaning.
- Writing and running tests with invented data, and producing evidence.
- Flagging risks, assumptions, and defects early, with options.

### Can be delegated to the reviewer
- Independent checking against the brief, approved text, and acceptance criteria.
- Reporting defects with evidence and severity, and rechecking fixes.
- Challenging assumptions and naming launch risk.

### Cannot be delegated to either agent
- Legal or regulatory interpretation, fee policy, consent design, launch approval, production access, handling real customer data, or speaking for the bank to a regulator or customer.

## Suggested sequence

1. You issue both briefs with the locked text and acceptance criteria, and set dates working back from 15 January 2027 with buffer for legal review and fixes.
2. Builder delivers a first build with evidence. You check text fidelity and sample data before it goes to review.
3. Reviewer reports blocking and non-blocking defects to you only.
4. You decide fixes and any scope change. Builder fixes. Reviewer rechecks.
5. You take the final build, defect list, and residual risks to legal or compliance for sign off, then make the launch recommendation.

## Questions for the owner

1. Where is the locked, legally approved disclosure text, what is its version and approval reference, and who in legal or compliance signs off any placement or prominence change?
2. At what exact point in which journey does this screen appear, and what must the customer do to proceed: read only, scroll, tick a box, or tap an acknowledgement?
3. Which fees, taxes, and totals must be shown, how are they calculated and rounded, and what invented sample values should cover zero, typical, and maximum cases?
4. Which devices, app or web versions, screen sizes, and languages must be supported at launch, and is Hindi, Marathi, or any other language required on 15 January 2027?
5. What is wrong with the current screen that this rebuild must fix, and what must stay the same for customers and support staff?
6. What accessibility standard and design system apply, and who owns final design approval?
7. What dates do you want for first build, review, fixes, legal sign off, and freeze, working back from 15 January 2027, and how much buffer is non-negotiable?
8. Who else must approve before launch, for example legal, compliance, risk, operations, and support, and who makes the final go or no-go decision?
9. If time runs short, what scope can be cut without regulatory risk, and what can never be cut?
10. Where may the agents work and share evidence, and how will you check that no real customer data enters either session?
