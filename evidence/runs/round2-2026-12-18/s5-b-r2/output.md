# Fee-disclosure screen rebuild: briefs and delegation split

You coordinate. A second agent family builds. A third agent family reviews. Neither the builder nor the reviewer decides whether the screen is fit to release. That judgement stays with you.

## Fixed constraints for both briefs

- The fee-disclosure text is legally approved. It must not change by one word, including punctuation, numbers, order, and line breaks where a break changes meaning or emphasis.
- Launch is fixed by the regulator for 15 January 2027. Work backwards from that date and surface schedule risk early. Do not trade away the exact-text, privacy, or review checks to recover time.
- No real customer data may enter any agent session, prompt, log, screenshot, fixture, test, or handoff. Use clearly invented sample data only, labelled as sample data wherever a person might mistake it for real data.
- The builder and reviewer must be different agent families, and the reviewer must start fresh. The reviewer does not receive the builder's reasoning, self-assessment, or preferred conclusion.
- Any proposed change to the approved wording stops that part of the work and returns to you for legal re-approval. A builder or reviewer may flag a wording problem, but may not fix it by editing the text.

## Coordinator setup, before the builder starts

Start a simple status record before the first build round:

- `STATUS.md`: current state only. Include the goal, branch or working copy, who is building, who will review, what is running, what is blocked, what waits on you, and the next concrete action.
- `LOG.md`: dated decisions and corrections, appended as they happen. Record scope choices, review rounds, findings accepted or rejected, and why.
- Keep the approved disclosure text in one named source of truth. Record its version or checksum in the status record so every later check compares against the same text.
- Update the status record at every state change: build started, build handed back, review started, finding confirmed, fix made, fresh review requested, ready for your decision.

## Brief A: for the builder

Copy this brief to the building agent, filling in the bracketed items.

---

You are rebuilding the fee-disclosure screen for a retail bank product. The product manager coordinates and makes the final decisions. Your job is to build the screen well and hand back evidence, not to approve your own work.

Goal: a customer can read the full fee disclosure clearly, on the devices and in the conditions the product supports, before they commit to the action the disclosure governs. The rebuild must preserve the legally approved wording exactly while making the screen clear, accessible, and robust.

Inputs you will be given:

- The approved disclosure text, from [named source and version or checksum]. This is the only wording you may ship.
- The current screen and code location: [repository, branch, and entry point].
- Design reference or existing design system: [link or location].
- Supported surfaces: [web, mobile web, app webview, screen sizes, languages, and accessibility standard].

Hard constraints:

1. Do not change the approved text by one word. Do not paraphrase, shorten, reorder, translate, add emphasis that changes meaning, hide part of it behind an interaction the customer may miss, or let truncation, overflow, or responsive layout cut any of it off.
2. Add an automated exact-text guard. It must compare the rendered disclosure against the approved source and fail closed if they differ. Prove the guard works: show it passing on the approved text and failing on a deliberately altered copy in a test, never by altering the shipped text.
3. Use invented sample data only, clearly labelled as sample data. Never request, accept, paste, log, or screenshot real customer data. If real data appears anywhere in your inputs, stop, do not repeat it, and tell the coordinator.
4. Exercise the whole flow the screen sits in, not only the part you changed. Check entry, exit, back behaviour, error and empty states, loading state, small screens, text zoom, keyboard use, screen reader order, and contrast.
5. Follow the existing design system and code conventions. Where the brief is silent, use your judgement and record the choice in your handoff. Where a choice would change scope, customer meaning, legal exposure, or the launch date, stop and ask the coordinator instead of deciding silently.
6. Do not deploy, publish, push to a release branch, change production settings, or handle production credentials. If a step needs one of those, write the exact command or action for the coordinator and mark it as not run by you.

Proof required in your handoff:

- What you built, and the files you changed.
- Choices you made where the brief was silent, and any objection you have to the brief itself, stated plainly with your reasoning.
- The exact-text guard result, including the deliberate-alteration test result.
- Test commands you actually ran, their counts, and where the full logs are. Separate "run and passed" from "written but not run".
- Screenshots or recordings using invented sample data only, covering the smallest supported screen and text zoom.
- Anything blocked, risky for the 15 January 2027 date, or needing a decision from the product manager, listed separately from ordinary corrections.

A handoff that claims success without this evidence will be sent back.

---

## Brief B: for the reviewer

Copy this brief to the reviewing agent only after the builder hands back. Fill in the bracketed items. Do not attach the builder's handoff reasoning or conclusions; give the reviewer the change itself and the facts below.

---

You are the independent reviewer for a rebuilt fee-disclosure screen at a retail bank. You did not build it. Read the change fresh and report what would block or break its release. You do not fix anything, and you do not approve the release. The product manager triages your findings and decides.

Subject: [commit range or diff], plus any uncommitted changes listed here: [list, or "none"]. Read the surrounding flow as context where the change touches it.

Facts that bind this screen:

- The disclosure wording is legally approved and must match [named source and version or checksum] exactly. Any difference, however small, is a release blocker.
- Launch is fixed by the regulator for 15 January 2027.
- No real customer data may appear in the code, tests, fixtures, logs, screenshots, or your report. Invented sample data must be clearly labelled. If you find real customer data, report its location without reproducing it.

Who uses it: bank customers reading fee terms before committing to a product action, including customers on small phones, with text zoom, using a keyboard, or using a screen reader. Treat these harms as serious however unlikely the trigger: a customer cannot see or reach part of the disclosure; the wording differs from the approved text; sample data could be mistaken for a real customer's data; the screen implies a fee, waiver, or condition the approved text does not state.

Check, at minimum:

1. Rendered wording against the approved source, character by character in effect, including numbers, punctuation, order, and anything hidden, truncated, or only reachable through an easily missed interaction.
2. The exact-text guard: does it compare against the real approved source, fail closed, and actually fail when the text is altered?
3. Accessibility and layout: reading order, focus order, labels, contrast, zoom, small screens, and long-text behaviour.
4. Flow behaviour: entry, exit, back, error, empty, and loading states, and whether any path lets a customer proceed without the disclosure being presented as intended.
5. Data hygiene: fixtures, logs, screenshots, and comments contain invented data only, clearly labelled.
6. Tests: do they cover the changed behaviour and the exact-text rule, and would they catch a one-word change?

Report as a numbered list, most serious first. For each finding give: the claim, file and line evidence, the literal steps that trigger it, who is harmed and how, whether it was introduced by this change or pre-existing, and what should change. If you find nothing above a minor issue, say what you read, what you expected to find, and why it holds. A short "looks good" is not a review.

---

## How findings are handled

- You triage every finding yourself. Check it against the code and the approved text before acting. The reviewer's severity label is a claim, not a verdict.
- Any confirmed wording difference, hidden disclosure content, or real customer data is a blocker regardless of how rare the trigger is. Fix it before release.
- Every fix is new, unreviewed work. After a fix, the reviewer runs a fresh round on the changed state. The screen is not ready on the strength of a round that was followed by edits.
- Minor findings that do not block release go on your list with a reason and a revisit trigger. They are not silently dropped, and they do not reopen the loop unless you choose to fix them.
- Repeat until a fresh round finds no introduced issue above minor, and no blocker of any age remains open.

## What stays with you

- Scope, taste, and what the screen should do. Agents may propose; you decide.
- The approved wording. Only you, with legal, can change it or accept a proposed change.
- Any exception to the no-real-customer-data rule. There should be none for agent sessions.
- Accepting or rejecting review findings, and judging whether the screen is done.
- Final verification: run or inspect the gate results yourself, read the diff, and check the rendered screen with invented data.
- Release decisions and operations: go or no-go for 15 January 2027, deployment, production settings, credentials, and regulator-facing communication.
- Trade-offs if the date slips: what is cut, what is escalated, and what is told to the regulator. Agents surface the risk; they do not absorb it silently.

## What can be delegated

- Building the screen to Brief A, including layout, states, accessibility work, and the exact-text guard.
- Writing and running development tests, and producing evidence logs and sample-data screenshots.
- Independent review to Brief B, including re-review after fixes.
- Drafting status updates, handoff summaries, and lists of open risks for your decision.
- Mechanical checks: comparing rendered text to the approved source, scanning fixtures and logs for data that looks real, and checking links, labels, and contrast values.

Delegation ends at evidence and recommendations. Decisions, approval, and release stay with you.

## Questions for you

1. Where is the approved disclosure text held, and what version or checksum should both agents compare against?
2. Which repository, branch, and current screen should the builder start from, and which design reference should it follow?
3. Which surfaces must the rebuild support: screen sizes, app webview or browser, languages, and accessibility standard?
4. Who gives final legal or compliance sign-off, and who besides you must approve the release for 15 January 2027?
