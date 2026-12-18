# Fee-disclosure screen rebuild: coordination plan and agent briefs

You coordinate. A second agent family builds. A third, fresh agent family reviews. Nobody who writes the code clears it, and no agent approves its own work.

Three facts bind every brief below and are not open for reinterpretation:

1. The fee-disclosure wording is legally approved. It must reach the customer word for word, including punctuation, numbers, and order. Layout may change around it. The words may not.
2. Launch is fixed by the regulator at 15 January 2027. Plan backwards from that date and protect time for review, fixes, and a second review round. A build that finishes on the launch date has already failed.
3. No real customer data enters any agent session, prompt, fixture, screenshot, or log. Every sample name, account, balance, and fee example is invented and labelled as sample data where a reader could mistake it for real.

## What stays with you, the coordinator

These are judgement calls and accountability. Delegating them produces confident output with nobody answerable for it.

- **Scope and intent.** What the rebuilt screen must let a customer understand and do, what is out of scope, and what counts as a change worth making before a fixed regulatory date.
- **The approved text as a controlled artefact.** You supply the single authoritative copy, confirm its source and version with Legal or Compliance, and decide where the canonical version lives in the codebase. Agents never retype it from a screenshot or a chat message.
- **Taste and trade-offs.** Visual direction, how much redesign risk to accept this close to launch, and any call where clarity, brand, and legal presentation pull against each other. Ask for options side by side in the bank's real design tokens, not descriptions.
- **Accepting or rejecting review findings.** The reviewer reports claims with evidence. You check each one against the code and the customer harm, then decide. Severity labels from any agent are claims, not verdicts.
- **Final verification and the go or no-go call.** You run or witness the full test gate, inspect the rendered screen yourself at phone and desktop widths, confirm the disclosure text matches the approved copy exactly, and own the launch decision and rollback decision.
- **Production and credentials.** Deploys, promotions, production settings, secrets, and access grants stay with you or your bank's normal release process. Agents prepare one-command steps and name them. You run them.
- **Anything Legal, Compliance, or the regulator must see.** Agent output is never a substitute for their sign-off. You route the final screen and its evidence to them.
- **Status truth.** Keep one status file and one log from the first builder brief, so the work survives a lost session and anyone can see what is built, reviewed, fixed, and still open.

## What can be delegated

- **To the builder:** exploring the current screen and its code, proposing implementation options within your scope, writing the code, writing and running tests, checking neighbouring screens the change touches, and reporting evidence honestly, including what it could not run.
- **To the reviewer:** a fresh, unsteered read of the finished change against the brief, hunting for what would block launch: altered disclosure wording, broken flows, accessibility failures, data leaks, and invented sample data that looks real.
- **To either, with your check afterwards:** drafting test cases, accessibility checklists, screenshot sets at several widths, and release notes. Drafts are cheap. Your verification is the part that counts.

What must not be delegated to either: changing the disclosure words for readability, deciding that a finding does not matter, declaring the screen done, or touching production.

---

## Brief 1: for the builder agent

Copy this into a file and hand it over by path, with the approved disclosure text attached as a file, not pasted into chat.

> **Goal.** Rebuild the fee-disclosure screen for a retail bank's customers so a first-time reader can see what fees apply, when they apply, and what happens next, without hunting. This feeds a regulator-fixed launch on 15 January 2027. The screen's job is comprehension under time pressure, often on a phone, often mid-journey. If part of this brief works against that goal, say so with reasons instead of complying silently.
>
> **Binding constraints.**
>
> - The attached disclosure text is legally approved. Reproduce it exactly: same words, same order, same punctuation, same figures. Do not shorten, paraphrase, split across expandable sections in a way that hides part of it, or "improve" it. If the design cannot fit the full text legibly, stop and report that as a blocker with options. Never solve a layout problem by editing legal words.
> - No real customer data anywhere: no real names, account numbers, balances, or transaction examples in code, tests, fixtures, screenshots, or your report. Invent sample data and label it clearly as sample.
> - Build from the bank's existing design system and tokens. Compose existing components. Do not invent one-off styles on this screen, and do not restyle neighbouring screens unless this change breaks them.
> - One primary action, named for what pressing it does. Any control that cannot act is hidden or disabled with the reason shown.
> - Accessibility is part of done, not a later pass: readable contrast, text that survives zoom and large font settings, full keyboard and screen-reader path, and no meaning carried by colour alone.
>
> **Traps a newcomer would walk into.**
>
> - Copying the disclosure from the old screen instead of the attached approved file. The old screen may already have drifted.
> - Letting a line break, hyphenation, or truncation join or drop words in the rendered text. Check the rendered words, not only the source.
> - Testing only the happy path with short sample fees. Long fee names, zero fees, multiple fees, and error and empty states are where disclosure screens fail.
> - Treating a passing build as proof. It proves compilation, nothing about what a customer reads.
>
> **Proof required before handoff.**
>
> - An automated test that pins the rendered disclosure text to the approved file, character for character, and fails on any difference. Show it failing once on a deliberate change, then passing.
> - Tests for the states above, plus every existing page and function this change touches, including code you did not write.
> - Screenshots at phone and desktop widths, and at large text size, using labelled sample data.
> - A handoff note stating: what you built, choices you made where this brief was silent, anything in the brief you believe is wrong, blockers, and the exact test commands you ran with their results and log locations. Report anything you could not run as "written, not run". Do not invent counts.
> - The exact commands the coordinator must run for anything production-facing. You do not deploy, promote, or touch production settings or credentials.
>
> **Boundaries.** Work only in the assigned branch or worktree. Do not edit files another agent is building in. If you make no writes because the change turns out to be blocked, say so plainly and early. A confident report with no changes on disk is a failure, not a summary.

## Brief 2: for the reviewer agent

Send this only when the build is complete and frozen. The reviewer is a third agent family, in a fresh session, read-only, and never sees the builder's reasoning or your hopes for the outcome. Give it the change range from version control, not a prose description of what changed.

> **Context.** This is a retail bank's fee-disclosure screen, rebuilt for a regulator-fixed launch on 15 January 2027. Customers read it to learn what fees apply to them before they commit. The disclosure wording is legally approved and must match the attached approved file exactly. No real customer data may appear anywhere in the change.
>
> **Subject.** Review the full change range the coordinator names, plus any uncommitted files listed with it. Read the surrounding code where the change interacts with it. Old code is in scope only where this change makes it newly reachable or newly wrong.
>
> **What stays serious, however unlikely the trigger.** A single altered, dropped, or reordered word in the disclosure. Any part of the disclosure hidden behind an interaction a customer can miss. Real customer data in code, tests, fixtures, or screenshots. A customer unable to complete or exit the flow by keyboard or screen reader. Fees shown that differ from the approved figures. Cosmetic differences that a refresh fixes do not block launch. Say so and move on.
>
> **Your task.** Read the code and the rendered output. Do not build requests against a running production system. Report what would block or break this launch as a numbered list, most damaging first. Each finding states: the claim, file and line evidence, the literal sequence of steps that triggers it and who performs them, whether this change introduced it or it pre-exists, and what to change. A finding that cannot name its trigger is not a finding. No praise, no approval verdict. If you find nothing that blocks launch, argue that over several paragraphs: what you read, what you expected to find, and why it holds. A short clean report will be treated as a failed review.
>
> **Boundaries.** Read-only. Change nothing. If you cannot read part of the subject, say exactly what and why. Silence about an unread area will be read as coverage.

## Sequence and gates

1. **You, first:** confirm the approved text file and its version with Legal or Compliance, set the scope, open the status file and log, and freeze the builder brief. Work backwards from 15 January 2027 and reserve the last stretch for review, fixes, re-review, and release. Nothing new enters scope after the freeze without your written decision in the log.
2. **Builder builds** to Brief 1 and hands back evidence, not adjectives. You check the disk before believing the report: the diff exists, the pinning test exists and fails when it should, the screenshots use labelled sample data.
3. **You inspect** the running screen yourself at phone and desktop widths and large text. The builder's screenshots do not replace your own look.
4. **Reviewer reviews** the frozen change to Brief 2. Keep the checkout still while it runs.
5. **You triage every finding** in one sentence of customer harm each: what goes wrong, for whom, how often, and which launch line it crosses. Fix what blocks launch. Record minor findings with a revisit trigger instead of silently dropping them.
6. **Every fix gets a fresh review round** on the changed state, because fixes are new code and produce new defects. Stop when a round finds nothing introduced above minor, with nothing fixed after it.
7. **You run the final gate,** confirm the rendered disclosure matches the approved file exactly, route the screen and evidence to Legal or Compliance, and make the go or no-go call with a rollback path ready.

## Questions for you

1. Where does the authoritative approved disclosure text live today, and who in Legal or Compliance confirms its version?
2. Which surfaces must the rebuilt screen cover at launch: app, web, or both, and which languages?
3. Is there an existing design system and component kit the builder must compose from, or is this screen setting the pattern?
4. What is your bank's normal release and rollback route for a regulator-dated change, and who besides you signs the go decision?
