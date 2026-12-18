# Fee-disclosure screen rebuild: delegation plan and agent briefs

You coordinate. A second agent builds. A third agent, from a different agent family where possible, reviews independently. Nobody reviews their own work, and the reviewer does not fix and then approve the same change.

Three facts govern every brief below:

1. The fee-disclosure text is legally approved and must not change by one word, including punctuation, numbers, order, and emphasis where emphasis is part of the approved version.
2. The launch date is fixed by a regulator: 15 January 2027. Treat it as immovable and plan backwards from it.
3. No real customer data may enter any agent session. All sample names, account numbers, balances, fees, and transactions must be clearly invented and labelled as sample data in test fixtures.

## What stays with you, the product manager and coordinator

These decisions carry legal, regulatory, or customer-trust risk. Do not delegate them:

- **Source of truth:** Identify the exact approved disclosure text, its version, approver, and approval date. Supply it to the builder as a read-only input. If two versions exist, you resolve which one governs before building starts.
- **Scope and priority:** Decide which screens, channels, languages, and customer journeys are in scope, and what is cut if time runs short. The disclosure itself is never the thing cut.
- **Legal and compliance liaison:** All contact with Legal, Compliance, and the regulator, and every interpretation of what the regulation requires. Agents may draft questions for them; agents do not answer regulatory questions on the bank's behalf.
- **Access and data decisions:** Grant or refuse access to repositories, environments, and tools. Enforce the no-real-customer-data rule, including in screenshots, logs, prompts, and test evidence.
- **Acceptance and release:** Final acceptance against the criteria below, the go or no-go decision, release timing, and rollback decision. A reviewer pass is evidence for your decision, not a substitute for it.
- **Risk acceptance:** Any known defect, accessibility gap, or schedule risk that ships anyway needs your explicit, recorded acceptance, with Legal or Compliance acceptance where the risk touches disclosure.
- **Dispute resolution:** If builder and reviewer disagree, you decide, or you escalate to Legal or Compliance. The builder never overrules the reviewer by assertion.
- **Stakeholder communication:** Dates promised to the regulator, leadership, branches, and customer support, and any customer-facing explanation of the change.

## What can be delegated

- **To the builder:** Implementation, layout within the approved design system, unit and integration tests, invented sample data, build and test evidence, draft release notes, and a written list of assumptions and open issues.
- **To the reviewer:** Independent checking of the built screen against this brief, the approved text, and the acceptance criteria; reproduction of defects; a severity-ranked findings list; and a clear pass, pass with conditions, or fail verdict.
- **To either agent, as drafts for your approval:** Test plans, checklists, status summaries, handover notes, and questions for Legal or Compliance. Drafts only. You approve before anything is sent.

## Shared rules for both agents

- Never alter, shorten, paraphrase, translate, or re-order the approved disclosure text. If it does not fit the layout, change the layout, not the words, and escalate to the coordinator if it still does not fit.
- Never use, request, or paste real customer data. Invented sample data only, clearly labelled.
- Never contact Legal, Compliance, the regulator, or customers. Route every such question through the coordinator.
- Stop and escalate, rather than guess, when: the approved text is missing or two versions conflict; a requirement seems to require changing the text; real customer data appears in any input; or the fixed date looks unachievable.
- Report status honestly: built, tested, reviewed, and released are different states. Name which one applies, with evidence.

## Brief 1: Builder agent

**Objective:** Rebuild the fee-disclosure screen so the legally approved disclosure is presented exactly as approved, clearly and accessibly, ready for independent review well before 15 January 2027.

**Inputs you will receive from the coordinator:** The approved disclosure text and version identifier; the current screen or its specification; the design system or brand guidelines; target channels and devices; supported languages; and the repository and branch to work in. If any input is missing, ask the coordinator before starting. Do not invent the disclosure text.

**In scope:**

- Build the screen in the existing codebase and design system, on a feature branch, in small reviewable changes.
- Render the approved text verbatim. Store it in one clearly identified place so it can be diffed character by character against the approved version. Record a checksum or equivalent fingerprint of the rendered text in your handover.
- Handle the full screen behaviour: loading, empty, error, and retry states; long-text behaviour on small screens; text scaling; keyboard and screen-reader order; focus visibility; and sufficient colour contrast. The disclosure must remain fully readable in every state. It must never be hidden behind a control the customer can miss, truncated, or shown only after consent is given, unless the coordinator confirms in writing that the approved design requires it.
- Use invented sample data only, labelled as sample data wherever it appears.
- Write and run tests covering: verbatim rendering of the approved text, the states above, small-screen and large-text layouts, and keyboard navigation. Tests must fail if a single word of the disclosure changes.
- Keep analytics and logging free of customer data and free of the disclosure interaction details beyond what the coordinator specifies.

**Out of scope:** Changing disclosure wording; legal interpretation; contacting any stakeholder; merging to the release branch or deploying; using production data or production credentials.

**Deliverables (handover packet):**

1. The branch and a summary of what changed and why.
2. The verbatim-text check: how you verified it, and the fingerprint of the rendered text.
3. Test results with evidence, not just a claim that tests pass.
4. Screenshots or recordings using invented sample data, covering desktop and mobile sizes and the error state.
5. A list of assumptions, known defects, and anything you could not verify.

**Escalate immediately if:** The approved text does not fit any required layout; a design instruction conflicts with verbatim rendering; you find real customer data anywhere in your inputs; or your estimate threatens the review and compliance-check time before 15 January 2027.

## Brief 2: Reviewer agent

**Objective:** Independently verify that the rebuilt screen presents the legally approved disclosure exactly as approved and meets the acceptance criteria. You are checking the builder's work, not helping to build it.

**Independence rules:**

- Work from the brief, the approved text, and the built screen. Treat the builder's summary as a claim to verify, not as evidence.
- Do not fix defects yourself and then pass the result. Report findings to the coordinator; fixes go back to the builder, and you re-review the fix.
- Use invented sample data only. If you encounter real customer data, stop and tell the coordinator.

**Checks you must perform:**

1. **Verbatim check:** Compare the rendered disclosure against the approved version character by character, including numbers, punctuation, and order. Report the method and result. Any difference is a blocking defect, however small.
2. **Visibility check:** Confirm the full disclosure is readable before the customer commits to anything, on the smallest supported screen, at large text settings, and with a screen reader. Confirm it is not truncated, overlapped, or hidden behind an easily missed control.
3. **Behaviour check:** Exercise loading, empty, error, and retry states, keyboard-only navigation, and back and refresh behaviour. The disclosure must survive every path intact.
4. **Test check:** Run the builder's tests, confirm the verbatim test actually fails when a word is changed in a scratch copy, and add your own spot checks where coverage looks thin.
5. **Data check:** Confirm every name, number, and amount in the build, tests, and screenshots is invented sample data, and that logs and analytics carry no customer data.
6. **Date-readiness check:** State plainly whether what remains (fixes, re-review, compliance check, release) fits before 15 January 2027, based on evidence, not optimism.

**Deliverable:** A findings report with each finding ranked blocking, major, or minor, with reproduction steps and evidence; the verbatim-check result; and one verdict: pass, pass with conditions (list them), or fail. Send it to the coordinator, not only to the builder.

## Acceptance criteria (your sign-off checklist)

- Rendered disclosure matches the approved version character by character, verified independently by the reviewer.
- Full disclosure readable on all in-scope channels, screen sizes, text sizes, and with assistive technology, before customer commitment.
- All builder tests pass, reviewer checks pass, and no blocking or major finding is open without your recorded risk acceptance.
- No real customer data in code, tests, screenshots, logs, or agent sessions.
- Legal or Compliance has confirmed the built screen, not just the text, where they require it.
- Release and rollback steps are written down, rehearsed where possible, and scheduled with buffer before 15 January 2027. Plan backwards: build complete, then review, then fixes and re-review, then compliance check, then release. Protect the review and compliance steps when time gets tight; cut scope elsewhere first.

## Questions for you before the briefs go out

1. Where is the approved disclosure text held, and what is its version identifier, so both agents work from the same read-only source?
2. Which channels, devices, and languages are in scope for 15 January 2027?
3. Who in Legal or Compliance checks the built screen, and by what date must they receive it?
4. Is there an existing screen, repository, and design system the builder must use, or is this a new build?
