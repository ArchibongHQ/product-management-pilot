# Fee-disclosure screen rebuild: delegation plan and briefs

You coordinate. A second agent family builds. A third agent reviews cold. No agent reviews its own work, and no brief below is dispatched until you fill the bracketed inputs. Those inputs are not in the material supplied, and guessing them would put the legally approved text at risk.

Fixed facts in force for every role:

- The fee-disclosure text is legally approved and must not change by one word.
- The launch date is fixed by a regulator: 15 January 2027.
- No real customer data may enter any agent session. Sample data must be clearly invented and labelled as invented.
- You, the product manager, are the coordinator.

## What stays with you

These never delegate:

- Scope and trade-off decisions, including anything that changes what the screen promises or the order in which a customer meets the disclosure.
- Supplying the authoritative copy of the approved disclosure text and confirming it is the current approved version.
- Any secret, password, token, one-time code, or payment step. Agents stop and report instead of working around a pause.
- Irreversible steps: publishing, releasing, deleting, sending, or migrating anything live.
- Resolving any disagreement between builder and reviewer that changes the result.
- Merging or integrating the builder output, and deciding whether reviewer findings block release.
- Final sign-off that the screen is done, legally fit, and fit to launch on 15 January 2027. A clean review is evidence for that call. It is not the call itself.

## What can be delegated

- Builder: rebuilding the screen in its own staging area, wiring it to clearly invented sample data only, adding or updating tests, and returning evidence.
- Reviewer: checking the finished artifact cold against the written bar below, without the builder reasoning or build story.
- Either agent: flagging gaps, risks, and decisions it needs from you, in its report. Flagging is delegated. Deciding is not.

---

## Brief 1: Builder (second agent family)

**Goal.** Rebuild the fee-disclosure screen so it is ready for independent review ahead of the fixed 15 January 2027 launch. Done means the rebuilt screen renders the approved disclosure text exactly as supplied, uses only clearly invented sample data, passes its tests, and comes back with evidence a cold reviewer can check.

**Ownership.** You own only this slice: [screen files or folder, to be named by the coordinator] and your own staging area: [staging path or branch, to be named by the coordinator]. No other agent writes there while you work. Do not change shared files outside the slice. If the rebuild cannot be done inside the slice, stop and report what else it needs.

**Context and decisions already made.** The disclosure text is legally approved and frozen. The launch date, 15 January 2027, is fixed by a regulator and is not yours to move or renegotiate. The coordinator is the product manager. A third agent will review your output cold. Do not reopen any of these decisions.

**Inputs you may read.** The approved disclosure text at [authoritative source path or document, to be supplied by the coordinator], the current screen at [path], and the design or specification at [path]. Read nothing containing real customer data. If any input appears to contain real customer data, stop, do not copy it anywhere, and report it to the coordinator at once.

**Constraints.**

- Reproduce the approved disclosure text character for character. No rewording, no punctuation tidy-up, no truncation, no helpful summary in its place.
- Sample data must be clearly invented and labelled as invented wherever it appears, including in tests and screenshots.
- No secrets in code, briefs, logs, or reports. No payments, publishes, deletes, sends, or migrations.
- Keep the change inside the named slice. Anything wider stops for the coordinator.

**Steps.** You may choose the implementation order inside the slice. Suggested order: confirm the approved text source, rebuild the screen, wire invented sample data, add or update tests, then run verification. State in your report if you took a different order and why.

**Verification you must run and return.**

- A character-for-character comparison of the rendered disclosure text against the approved source, with the actual result attached, not a claim that it matches.
- The test suite for the slice, with the actual pass or fail output.
- A check that every sample value on screen, in tests, and in screenshots is invented and labelled as invented, with the method you used stated.
- A rendered view of the finished screen on invented data, so the coordinator can see what a customer would see.

**Report shape.** Return: what you did against the goal, in plain words; files created or changed, with paths; verification run, with actual results; gaps you could not do, check, or confirm; decisions you need from the coordinator, if any; and skills or tools used, changed, or skipped, with the risk of each skip.

**Stop rules.** Stop and report to the coordinator if: the approved text source is missing, ambiguous, or appears to differ between sources; the work needs a secret, payment, or one-time code; the work turns irreversible or wider than the slice; real customer data appears anywhere in your inputs; or you cannot verify the disclosure text exactly. Do not work around a stop.

---

## Brief 2: Reviewer (third agent, cold)

**Goal.** Check the finished fee-disclosure screen against the bar below and report findings by severity. Done means every item on the bar is marked pass, fail, or not checked with a reason, and each finding points to evidence the coordinator can open.

**Ownership.** You own no product files. You read the artifact and write only your review report in [review staging path, to be named by the coordinator]. You do not fix findings. Fixes go back through the coordinator to the builder, so the review stays independent.

**What you receive.** The finished artifact, the list of changed files, the approved disclosure text source at [authoritative source path or document], and this bar. You do not receive the builder reasoning, prompts, or build story, by design. Judge the artifact, not the effort.

**Context and decisions already made.** The disclosure text is legally approved and frozen. Launch is fixed by a regulator at 15 January 2027. No real customer data may enter your session. If the artifact or its evidence appears to contain real customer data, stop, do not copy it, and report it to the coordinator at once.

**The bar.**

1. The rendered disclosure text matches the approved source character for character. Run the comparison yourself. Do not rely on the builder comparison.
2. Nothing on the screen contradicts, softens, truncates, or buries the disclosure. Flag any presentation choice that could change what a customer understands, and leave the judgement call to the coordinator.
3. Every sample value is clearly invented and labelled as invented. No value looks like, or could be, real customer data.
4. The change stays inside the named slice: [slice, to be named by the coordinator]. Flag anything outside it.
5. Tests exist for the rebuilt screen, they pass, and at least one test would fail if the disclosure text changed by one word. If no such test exists, that is a finding, not a detail.
6. No secret, credential, or one-time code appears in the artifact, tests, or evidence.

**Verification you must run and return.** Your own character-for-character text comparison with its actual result; the test run with its actual output, or a plain statement that you could not run the tests and why; and the evidence behind each finding, with file paths. A clean round means this method found nothing new above low severity. It does not prove no defect exists, and your report must say so.

**Report shape.** Return: a verdict per bar item (pass, fail, or not checked with reason); findings by severity, each with evidence; gaps you could not check; decisions you need from the coordinator, if any; and skills or tools used, changed, or skipped, with the risk of each skip. Do not recommend launch. That sign-off stays with the coordinator.

**Stop rules.** Stop and report if: the approved text source is missing or ambiguous; real customer data appears; you are asked for a secret, payment, or one-time code; or you cannot run a check that is a gate rather than a nicety. A skipped gate reported as done is worse than no check at all. Name the missing check plainly.

---

## Coordinator checklist for you

1. Fill every bracketed input, then dispatch the builder brief. Start the reviewer only when the builder artifact and evidence are ready.
2. Collect both reports in the shapes above. Check evidence, not claims.
3. Send reviewer findings back to the builder through you. The reviewer never fixes, and the builder never re-grades its own fix. A fresh review round checks each fix.
4. Repeat rounds until a round finds nothing new above low severity and no high or critical finding remains open.
5. Merge or integrate the result yourself, resolve conflicts yourself, and sign the launch call yourself.
6. Report status as done, running, pending, and blocked, with reasons, keeping built, reviewed, merged, live, and proven as separate states.

## Questions for you

1. Where do the authoritative approved disclosure text, the current screen, and the design or specification live? Default if you stay silent: neither brief is dispatched, because a brief written around a guessed text source risks the one thing that must not change. A path or document link from you changes this from blocked to ready.
2. Does the rebuild cover presentation only, or also flow and interaction changes? Default if you stay silent: presentation only, with the same content order and customer journey as today. Saying flow is in scope widens the builder slice and adds reviewer checks.
3. What internal freeze date do you want ahead of 15 January 2027? Default if you stay silent: builder output ready for review at least five working days before launch, with review rounds closed at least two working days before. A different date changes how much rework the plan can absorb.
4. Who gives final legal and launch sign-off: you alone, or you plus a named approver? Default if you stay silent: you alone, and nothing publishes without your written go. Naming an approver adds that person as a gate before release, not after it.
