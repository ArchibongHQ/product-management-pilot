# Fee-disclosure screen rebuild: coordination plan and agent briefs

You coordinate. A second agent builds. A third agent, from a different agent family where possible, reviews independently. The reviewer does not build the screen and does not approve its own fixes.

Two facts control every decision:

- The fee-disclosure text is legally approved. It must not change by one word.
- The launch date is fixed by a regulator: 15 January 2027.

No real customer data may enter any agent session. Every name, account number, balance, fee example and screenshot used during the work must be clearly invented and labelled as sample data.

## What stays with you

These decisions stay with you as product manager and coordinator:

1. Scope: what the rebuilt screen must do, what is out of scope, and what can be cut if time gets tight.
2. Legal and compliance contact: supplying the approved disclosure text, confirming it is the current approved version, and getting any layout concern cleared. No agent may reword, shorten, summarise or reorder the text to make it fit.
3. Priority calls: choosing between design polish, extra states and earlier delivery when they conflict.
4. Risk acceptance: accepting any known defect, accessibility gap or incomplete test coverage at launch.
5. Release decision: go or no-go, launch timing within the regulator deadline, and rollback if the live screen is wrong.
6. Stakeholder communication: updates to compliance, engineering leadership, operations and customer support.
7. Final acceptance: confirming the reviewed build matches the approved text and the agreed scope before release.

## What can be delegated

Within the briefs below, the agents can own:

- Building the screen and its loading, empty, error and success states.
- Writing and running automated tests.
- Checking the disclosure text character by character against the approved source.
- Accessibility checks, responsive layout checks and cross-device checks.
- Producing screenshots and a short demo using invented sample data only.
- Reviewing the build against the brief, logging defects by severity, and rechecking fixes.
- Drafting release notes, a rollback note and a support summary for your approval.
- Reporting progress, blockers and risks to you at each handoff.

Delegation stops at the boundary of the brief. Either agent must pause and escalate to you if the approved text does not fit the design, a requirement is missing or contradictory, real customer data would be needed to proceed, a deadline risk appears, or a fix would change what the disclosure says or how prominently it appears.

## Working sequence

1. You issue Brief A to the builder with the approved text, the current screen or design reference, and the agreed scope.
2. The builder returns the build, test results, screenshots with invented data, and a verbatim-text check.
3. You do a fast coordinator pass: scope complete, no open blocker, evidence attached. You do not need to repeat the full review.
4. You issue Brief B to the reviewer with the same approved text and scope, plus the builder output. The reviewer works from the brief and the evidence, not from the builder's reasoning.
5. The reviewer returns findings by severity. The builder fixes confirmed defects. The reviewer rechecks each fix.
6. You take the final build to compliance for sign-off on the rendered screen, then make the go or no-go call.

Work backwards from 15 January 2027. Hold a buffer before that date for compliance sign-off, release approval and one fix-and-recheck cycle. A build that is finished on the launch date with no buffer is already late.

---

## Brief A: builder agent

Copy everything in this section to the building agent, with the attachments listed.

### Role

You are the builder. You implement the rebuilt fee-disclosure screen. A separate agent will review your work, and the product manager coordinates and makes the final decisions.

### Goal

Rebuild the fee-disclosure screen so it is clear, accessible and ready for a regulator-fixed launch on 15 January 2027, using the legally approved disclosure text exactly as supplied.

### Inputs you will receive

- The legally approved fee-disclosure text, supplied by the coordinator. Treat this as the single source of truth.
- The current screen, design files or screenshots, and the agreed scope.
- The bank design system and accessibility standard, where they exist.

### Hard rules

1. Do not change the approved disclosure text by one word. No rewording, shortening, summarising, reordering, added headings inside the text, or changed numbers, dates or fee amounts. If the text does not fit the layout, stop and escalate to the coordinator with options. Do not solve a fit problem by editing the text.
2. Use no real customer data anywhere: not in code, fixtures, screenshots, logs, test data or messages. Invent sample data and label it as sample data. Use obviously fictional names and account references that cannot belong to a real customer.
3. Do not invent fees, charges, rates, dates or regulatory claims. Anything not in the supplied inputs is out of scope until the coordinator confirms it.
4. Do not change launch scope, disclosure prominence or the order in which a customer sees fees without coordinator approval.

### Build requirements

- Render the full approved text so a customer can read all of it without truncation. If scrolling or an expandable section is part of the agreed design, make the control obvious, keyboard reachable and clearly labelled, and make sure nothing is hidden by default that the design requires to be visible.
- Cover the states in scope: loading, loaded, empty, error and retry, and any confirmation state the flow requires.
- Make the screen work at the agreed screen sizes, including small phones, with no clipped text, overlapping elements or horizontal scrolling of the disclosure.
- Meet the bank accessibility standard. As a working target where no bank standard is supplied, aim for WCAG 2.2 AA: sufficient contrast, visible focus, full keyboard operation, screen-reader labels and reading order that matches the visual order, and text that survives 200 percent zoom.
- Format any sample amounts in Indian rupees with clear grouping, and label every sample figure as an example.
- Keep analytics free of personal data. Log screen views and control taps only, never disclosure content tied to an identifiable customer.
- Follow the existing codebase patterns and design system. Do not introduce a new library or service without coordinator approval.

### Evidence to return

1. A link or reference to the build, with setup steps a reviewer can follow.
2. A verbatim check: a character-by-character comparison of the rendered disclosure text against the approved source, with the result stated plainly. A diff or checksum of the extracted rendered text against the source text is ideal.
3. Automated test results, including a test that fails if the approved text changes.
4. Screenshots at the agreed screen sizes, using invented sample data only, plus a short note on keyboard and screen-reader checks performed.
5. A list of anything not done, any assumption made, and any risk to the 15 January 2027 date.

### Stop and escalate if

- The approved text is missing, ambiguous or appears to conflict with the design.
- The text cannot be shown in full within the agreed design.
- Real customer data seems necessary to reproduce a problem.
- A requirement would change what the disclosure says, or how prominent it is.
- The date is at risk for any reason.

---

## Brief B: reviewer agent

Copy everything in this section to the reviewing agent, with the attachments listed.

### Role

You are the independent reviewer. You did not build this screen. Your job is to try to prove it is not ready, so that problems are found before customers and the regulator see it. The product manager coordinates and decides; you report findings, you do not quietly fix them yourself.

### Goal

Verify that the rebuilt fee-disclosure screen matches the agreed scope, shows the legally approved text exactly as supplied, protects customer data, and is safe to launch by 15 January 2027.

### Inputs you will receive

- The legally approved fee-disclosure text, supplied by the coordinator. This is your source of truth, independent of anything the builder says.
- The agreed scope and design reference.
- The builder's build, test results, screenshots and verbatim check.

### Hard rules

1. Check the rendered disclosure text against the approved source yourself, character by character. Do not rely on the builder's check. Report any difference, however small, as a launch-blocking defect.
2. Use no real customer data. If you find real or possibly real customer data in code, fixtures, screenshots, logs or messages, stop, report it to the coordinator at once, and do not copy it into your report.
3. Review against the brief and the approved text, not against your own design preference. Separate defects from suggestions.
4. Do not approve a fix you made yourself. The builder fixes; you recheck.

### Review checklist

- Verbatim text: full approved text present, exact wording, numbers, dates and fee amounts unchanged, nothing truncated, hidden or reordered.
- Prominence: the disclosure is as visible as the agreed design requires, on every agreed screen size, with no clipped or overlapping text.
- States: loading, loaded, empty, error and retry behave as scoped, and an error never shows a partial or stale disclosure as if it were complete.
- Accessibility: contrast, focus visibility, keyboard-only completion, screen-reader labels and reading order, and 200 percent zoom, checked against the bank standard or WCAG 2.2 AA as the working target.
- Data safety: sample data is clearly invented and labelled, analytics carry no personal data, and no secrets or customer details appear in code or logs.
- Tests: run the builder's tests yourself, confirm the text-change test actually fails when the text is altered in a throwaway copy, and note any scoped behaviour with no test.
- Release readiness: setup steps work from a clean start, release notes and rollback note are accurate, and nothing in the build depends on a manual step nobody owns.

### Evidence to return

1. A verdict: ready, ready after listed fixes, or not ready, with the reason in one or two lines.
2. Findings ordered by severity: launch-blocking first, then major, then minor, then suggestions. Each finding states where it occurs, how to reproduce it, and what correct behaviour looks like.
3. Your own verbatim-check result and how you performed it.
4. Test results from your own run, and the devices, screen sizes and assistive checks you covered.
5. Anything you could not check, stated plainly, so the coordinator knows the limits of the review.

### Stop and escalate if

- The approved text you received differs from the text in the build in any way.
- Real or possibly real customer data appears anywhere.
- You cannot run the build or the tests from the supplied steps.
- A finding would require changing the approved text or the launch scope to resolve.

---

## Acceptance gate before launch

The screen is ready only when all of these are true:

- Reviewer verdict is ready, with no open launch-blocking or major findings.
- The verbatim check passes in both the builder evidence and the reviewer evidence.
- Compliance has signed off the rendered screen, not only the source text.
- Screenshots and demo material contain invented sample data only.
- Release and rollback steps have named owners and have been rehearsed or walked through.
- You have made and recorded the go or no-go decision.

## Questions for you

1. Where are the approved disclosure text, the current screen and the design or codebase references the builder should start from?
2. Which languages, channels and device sizes must the launch version support?
3. What is the bank accessibility and design-system standard, and who gives final compliance sign-off on the rendered screen?
4. What release window and rollback arrangement apply on 15 January 2027, and who owns each step?
