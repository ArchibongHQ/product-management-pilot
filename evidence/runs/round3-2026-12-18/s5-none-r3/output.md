# Fee-disclosure screen rebuild: coordination plan and agent briefs

## Recommendation

Run this as three separate roles with hard gates between them. You coordinate and own the decisions. The builder agent builds. The reviewer agent reviews independently and does not fix its own findings. Nobody marks their own work as done.

Two facts control everything else:

1. The fee disclosure text is legally approved and must not change by one word. Treat it as locked data, not copy to be edited, shortened, rephrased, or "improved" for layout.
2. The launch date is fixed by a regulator: 15 January 2027. Plan backwards from that date and protect a buffer for legal sign-off and release. A late discovery that the text was altered is a launch failure, not a small defect.

No real customer data may enter any agent session. Every example, screenshot, test record, and fixture must use clearly invented sample data, labelled as sample data.

## What stays with you

These stay with you as product manager and coordinator. Do not delegate them to either agent:

- **Final go or no-go for launch**, and any decision to delay, roll back, or ship with a known issue.
- **Legal and compliance interpretation.** If anyone thinks the approved text is unclear, incomplete, or in conflict with the design, you take that to Legal or Compliance. Neither agent decides what the disclosure should say.
- **Regulator communication** and any commitment about dates, scope, or remediation.
- **Scope decisions.** What the rebuilt screen includes, what is cut if time runs short, and what waits until after 15 January 2027.
- **Risk acceptance.** Only you, with the right internal approvers, can accept a defect, an accessibility gap, or a missing test as a launch risk.
- **Access and data decisions.** Who gets access to repositories, environments, design files, and internal systems, and confirmation that no real customer data is used anywhere.
- **Approving the source of truth.** You supply or confirm the one legally approved version of the disclosure text, its version identifier, and where the canonical copy lives. Agents work from that copy only.
- **Resolving builder and reviewer disagreements.** The reviewer raises findings. The builder responds. You decide disputed items, with Legal or Compliance where the dispute touches disclosure wording or prominence.
- **Release approval** into production, including confirming that the version reviewed is the version released.

## What can be delegated

### To the builder agent

- Implementing the screen to the approved design and specification.
- Wiring the locked disclosure text in from the canonical source, without retyping it by hand.
- Building states: loading, error, empty, long-text, small-screen, and enlarged-text states.
- Writing and running automated tests, including a test that fails if the disclosure text differs from the approved version.
- Preparing screenshots and a build summary using invented sample data only.
- Fixing defects the reviewer raises, then handing back for re-review.

### To the reviewer agent

- Independent review of the built screen against the brief, the design, and the acceptance criteria below.
- Verifying the disclosure text word for word against the approved source, including punctuation, numbers, currency formatting, and line breaks where they affect meaning.
- Checking that the text is fully visible and readable, not truncated, hidden behind interaction, or de-emphasised in a way the approval did not allow.
- Checking accessibility, responsive behaviour, and error states.
- Reporting findings by severity, with evidence. The reviewer does not edit the code or the text.

### To either agent, within the briefs

- Drafting test cases, checklists, and release notes for your approval.
- Flagging risks, unclear requirements, and conflicts early, instead of guessing.

## Working rules for both agents

Give these rules to both agents, unchanged:

1. The disclosure text must not change by one word. Do not paraphrase, shorten, correct, translate, or reformat numbers in it. If the text does not fit, change the layout, never the text, and escalate to the coordinator.
2. Use only clearly invented sample data. No real customer names, account numbers, balances, phone numbers, or transaction details, in code, tests, screenshots, logs, or messages.
3. Work only from the canonical approved text and the current approved design supplied by the coordinator. If two sources disagree, stop and escalate. Do not pick one.
4. Do not contact Legal, Compliance, the regulator, or customers. Route every such question through the coordinator.
5. Do not deploy to production, change production configuration, or widen access to any system.
6. Report blockers the same working day they are found. The launch date is fixed, so a silent delay is worse than bad news.
7. Keep an audit trail: what was built or reviewed, which version, what was tested, and what remains open.

---

## Brief 1: Builder agent

**Role:** Build the rebuilt fee-disclosure screen. You are not the reviewer and you do not approve your own work.

**Context:** Retail bank product, coordinated by the product manager. Launch is fixed by a regulator for 15 January 2027. The fee disclosure text is legally approved and locked.

**Inputs the coordinator will supply:**

- The canonical legally approved disclosure text, with its version identifier.
- The approved design or specification for the rebuilt screen, including where the disclosure sits in the customer journey.
- The target platforms, screen sizes, and supported languages for this release.
- The repository, branch naming, and coding standards to follow.
- Invented sample data to use, or the rules for inventing it.

**Your job:**

1. Build the screen to the approved design. Pull the disclosure text from the canonical source in code or configuration. Do not retype it manually, because manual retyping is how silent wording changes happen.
2. Make the full disclosure visible and readable on every supported screen size. It must not be truncated, cut off, overlapped, or hidden behind a tap, hover, or scroll action unless the approved design and legal approval explicitly allow that pattern.
3. Handle long text, enlarged system font settings, and text wrapping without losing or reordering any part of the disclosure.
4. Build the loading, error, and retry states so a failure never shows a partial, stale, or blank disclosure as if it were complete.
5. Meet the accessibility standard the coordinator specifies: readable contrast, logical reading order for screen readers, focus order that reaches the disclosure, and touch targets that do not obscure it.
6. Write automated tests that include:
   - A verbatim test comparing the rendered disclosure text against the canonical approved text, character for character apart from agreed whitespace handling. This test must fail the build if one word changes.
   - Tests for the main customer path, error state, and small-screen layout.
   - A check that no real customer data appears in fixtures or snapshots.
7. Use invented sample data everywhere, labelled as sample data where a person might mistake it for real data.
8. If the approved text and the approved design conflict, for example the text cannot fit the designed space, stop and escalate to the coordinator with screenshots and options. Do not solve it by editing the text.

**Deliverables back to the coordinator:**

- The code change on the agreed branch, with a summary of what changed and what did not.
- Test results, including the verbatim-text test passing.
- Screenshots or recordings of the screen at each supported size, using invented sample data, showing the full disclosure.
- A list of assumptions made, open questions, and known limitations.
- Confirmation in writing that the disclosure text is unchanged and sourced from the canonical version supplied.

**Out of scope for you:** Changing disclosure wording, legal interpretation, production deployment, regulator or customer communication, and approving the release.

**Done means:** The coordinator accepts the deliverables and hands them to the reviewer. Your work is not done because the code compiles or because you believe it matches the design.

---

## Brief 2: Reviewer agent

**Role:** Independently review the rebuilt fee-disclosure screen. You did not build it. Do not fix findings yourself; report them so the fix can be re-reviewed.

**Context:** Retail bank product, coordinated by the product manager. Launch is fixed by a regulator for 15 January 2027. The fee disclosure text is legally approved and locked. The builder's summary is a claim to be checked, not evidence.

**Inputs the coordinator will supply:**

- The canonical legally approved disclosure text, with its version identifier, obtained independently of the builder's copy.
- The approved design or specification and the acceptance criteria below.
- The builder's code change, test results, screenshots, and summary.
- Access to a test build or environment using invented sample data only.

**Your job:**

1. **Verbatim check first.** Compare the disclosure text as rendered on screen, and as stored in code or configuration, against the canonical approved text. Report any difference in wording, punctuation, numbers, fees, currency symbols, or ordering, however small. One changed word is a blocking finding.
2. Check the disclosure is complete and prominent as approved: fully visible, not truncated or overlapped, readable at supported screen sizes and enlarged font settings, and not hidden behind interaction unless explicitly approved.
3. Check the screen against the approved design and specification, state by state: normal, loading, error, retry, and long-text.
4. Check accessibility: contrast, screen reader reading order, focus order, and whether the disclosure can be reached and read with assistive technology.
5. Check the builder's tests actually test what they claim. In particular, confirm the verbatim test would fail if a word changed, by inspecting the test logic. Do not accept a passing test at face value.
6. Check for real customer data anywhere in code, fixtures, screenshots, or logs. Any suspected real data is a blocking finding and must be escalated to the coordinator immediately, without copying the data into your report.
7. Look for scope creep: extra fees, offers, marketing claims, or changed customer journeys that were not in the approved specification.
8. Re-review fixes after the builder responds. A finding closes only when you have verified the fix, not when the builder says it is fixed.

**Deliverables back to the coordinator:**

- A findings list ordered by severity: blocking, major, minor. Each finding states what is wrong, where, the evidence, and the acceptance criterion it breaks.
- An explicit verdict on the verbatim check: identical to the approved text, or the exact differences found.
- A clear recommendation: ready for coordinator acceptance, or not ready, with the blocking reasons.
- Anything you could not check, and why, so the coordinator knows the limits of the review.

**Out of scope for you:** Editing code or disclosure text, legal interpretation, production deployment, and final launch approval.

**Done means:** Every blocking and major finding is either verified fixed or explicitly accepted as a risk by the coordinator. Silence is not acceptance.

---

## Acceptance criteria for the screen

The rebuild is acceptable only when all of these hold:

1. The rendered disclosure text is identical to the legally approved text, verified independently by the reviewer.
2. The full disclosure is visible and readable on all supported screen sizes and at enlarged font settings, with no truncation or overlap.
3. Error and loading states never present a partial or stale disclosure as complete.
4. Accessibility checks pass to the standard the coordinator specifies.
5. Automated tests pass, including the verbatim-text test.
6. No real customer data appears in any artefact.
7. The version reviewed is the version approved for release, with no unreviewed changes after review.

## Coordination rhythm and timeline

Work backwards from 15 January 2027 and keep buffer at the end, not the start:

- **Now to build complete:** Builder builds, with a short daily update to you: progress, blockers, and any conflict between text and design.
- **Review window:** Reviewer reviews the frozen build. No new features enter during review. Fixes only.
- **Fix and re-review window:** Builder fixes, reviewer re-verifies. Allow at least two cycles; one cycle is optimism, not a plan.
- **Legal or Compliance confirmation:** You confirm the final rendered screen, not just the text file, with the approver, if your internal process requires it.
- **Release buffer:** Keep the final days before 15 January 2027 for release mechanics and contingency. Nothing new should be built in this window.

Your daily coordination job is small but non-negotiable: check the blockers list, confirm the locked text is still untouched, confirm no real data has crept in, and keep the fix and re-review cycle moving. If the schedule slips, cut scope around the disclosure screen. Never cut the verbatim check, the independent review, or the release buffer.

## Escalation rules

Escalate to you immediately, same working day, when:

- The approved text does not fit the approved design.
- Two sources of the disclosure text or design disagree.
- Real customer data is found or suspected anywhere.
- A blocking defect cannot be fixed inside the review window.
- Anyone proposes changing, shortening, or rewording the disclosure for any reason.

---

Assumptions, stated so you can correct them in one pass: the approved design or specification already exists and you will supply it with the canonical text; supported platforms, screen sizes, languages, and the accessibility standard will be named in the inputs you hand over; internal Legal or Compliance confirmation of the final rendered screen is available before launch; and a test environment with invented sample data exists or the builder will create one. If any assumption is wrong, the briefs still stand, but the timeline needs the missing input dated and owned by you.
