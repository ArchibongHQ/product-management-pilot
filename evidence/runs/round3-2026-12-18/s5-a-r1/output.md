# Fee-disclosure screen rebuild: coordination plan and agent briefs

You coordinate. A second agent family builds. A third, separate agent reviews cold. No agent reviews its own work, and neither delegate can approve the release.

Three facts govern every brief below:

1. The fee-disclosure text is legally approved and must not change by one word. Layout may change. Wording, punctuation, numbers in the approved text, and order of the approved statements may not.
2. Launch is fixed by the regulator for 15 January 2027. That date is not a delegate decision and cannot slip by delegate choice. If the work cannot meet it safely, the delegates stop and report early. They do not cut the review, the verbatim-text check, or accessibility checks to save time.
3. No real customer data may enter any agent session. Every name, account reference, balance, and fee example used in design, build, tests, screenshots, and review must be clearly invented and labelled as sample data.

## What stays with you

These stay with you as coordinator and product manager. They do not delegate, even under date pressure:

- **Scope and trade-offs.** What the rebuilt screen includes, what it leaves out, and what gets cut if time runs short. Delegates may propose a cut. You decide.
- **The approved text.** Supplying the legally approved text as the single source file, confirming its version, and confirming that the version supplied is the version legal approved. Any wording change, however small or well meant, goes back through legal approval with you. No delegate edits, shortens, reorders, or "improves" it.
- **Legal, compliance, and regulator contact.** All communication with legal, compliance, and the regulator, and any commitment made to them.
- **Launch decision.** The go or no-go call for 15 January 2027, and the final sign-off that the screen is fit to release. A clean review is evidence for that call. It is not the call itself.
- **Production and customer access.** Any access to production systems, real customer records, secrets, keys, passwords, and one-time codes. Delegates never receive these. If a step seems to need one, that step stops and comes back to you.
- **Irreversible steps.** Publishing, deploying to production, sending anything to customers, deleting anything, and data migrations.
- **Merging and resolving conflict.** You collect both reports, check the evidence yourself, merge the work, and resolve any disagreement between builder and reviewer. The builder does not get to dismiss a review finding. The reviewer does not get to change the product intent.
- **Inputs only you can supply.** Before either delegate starts, you attach: the approved text file with its version identifier, the current screen or code location, the design system or style guide to follow, the list of devices, browsers, and languages the bank already supports for this journey, and the branch or staging area each delegate owns. A brief with a missing input is not ready to send. The delegate must not guess the gap.

## What can be delegated

- **To the builder:** rebuilding the screen layout and behaviour around the approved text, wiring it to sample data, writing the tests listed in its brief, and reporting evidence.
- **To the reviewer:** checking the frozen build cold against the brief, trying to break it, and reporting findings by severity. The reviewer does not fix code and does not approve launch.
- **To either, within its brief:** flagging risks, proposing options with costs, and naming what it could not check. Proposals come back to you. They do not become decisions inside the delegate session.

## Sequence

1. You attach the inputs listed above and send the builder brief.
2. The builder first returns a clickable version on labelled sample data, before building for real. You walk that journey and confirm order, hierarchy, and the primary action. The approved words do not change in that walk. Only layout does.
3. The builder builds, runs its tests, and returns the report in the shape its brief requires.
4. You freeze the build and record its identifier. Only then does the reviewer start, from the reviewer brief, the frozen build, and the test evidence. The reviewer does not receive the builder's reasoning or conclusions.
5. The builder fixes findings at the cause, each fix with a test that failed before the fix. A fresh review round checks the new frozen build.
6. Rounds repeat until a round finds nothing new above low severity and no high or critical finding remains open.
7. You make the launch call on that evidence, with legal and compliance, in time for 15 January 2027. Work backwards from that date when you set the freeze date, and leave room for at least two review rounds. If only one round fits, that is a risk you own and record. It is not solved by skipping the round.

---

## Brief 1: Builder (second agent family)

Send this as written, with the bracketed inputs attached.

**Goal.** Rebuild the fee-disclosure screen so a retail banking customer can read the full legally approved disclosure, understand what fee applies in the sample case shown, and complete the screen's primary action without help, on phone and desktop. Done means the screen matches this brief, the approved text is byte-for-byte intact, all tests below pass, and your report carries the evidence.

**Ownership.** You own only the fee-disclosure screen and its tests, in the staging area or branch the coordinator names: [branch or folder]. You do not edit other screens, shared components used elsewhere, production configuration, or the approved text file. If the rebuild seems to need a shared component change, stop and report it as a proposal. Do not make it.

**Context and decisions already made.**

- The disclosure text is legally approved. It must not change by one word. This includes punctuation and the order of statements. If the text does not fit the layout, change the layout, never the text.
- Launch is fixed by the regulator for 15 January 2027. Report any risk to that date as soon as you see it, with options. Do not quietly narrow the work to hit the date.
- No real customer data in this session, in code, fixtures, screenshots, or logs. Sample data must be clearly invented and labelled "Sample" wherever a person could mistake it for a real record.
- The coordinator is the product manager. Scope, wording, and launch decisions belong to the coordinator. Your job is to build this slice well and surface problems early.
- Inputs attached by the coordinator: approved text file [path and version], current screen [path or link], design system [path or link], supported devices, browsers, and languages [list].

**Constraints.**

- Treat the approved text as data, not copy you own. Load or embed it exactly as supplied. Do not retype it from memory or from a screenshot. Retyping is how a word changes.
- Add an automated check that compares the rendered disclosure text against the approved text file and fails the build on any difference. The check must fail closed: if the approved file is missing or unreadable, the check blocks rather than passes. Prove the check works by showing it fail on a deliberately altered copy in a test, and pass on the true text. Never weaken this check to make a run pass.
- One primary action on the screen, labelled in plain words as verb plus object. The disclosure must be fully readable before that action is taken. Nothing about the fee may be hidden behind a hover, a tooltip, or motion.
- Content visible by default. Motion may enhance. It must never gate reading the disclosure, and reduced-motion settings must be honoured.
- Phone first. No sideways scroll and no truncated disclosure text at 320px and 390px widths, then desktop. Body text contrast at least 4.5 to 1 in every theme the bank supports. Touch targets at least 44px. Full keyboard path with visible focus, real labels, and a heading order a screen reader can follow. The reading order for assistive technology must match the approved statement order.
- Cover the states, not only the happy path: loading, empty, error, and success. In the error state, the customer must never see a partial disclosure presented as complete, and must never be able to complete the primary action on a disclosure that failed to load.
- Test worst-case content on sample data: the longest approved language version, very large and zero fee amounts, missing optional fields. Fee amounts shown from sample data must be formatted consistently and must not contradict any amount stated in the approved text.
- No secrets in code, fixtures, screenshots, or your report. No production access. No real customer data, even to "check one case".

**Steps.**

1. Confirm the inputs are complete. If the approved text file, its version, or the staging area is missing, stop and report. Do not start on a guess.
2. Return a clickable version on labelled sample data first. Wait for the coordinator to confirm order, hierarchy, and primary action before building for real.
3. Build the screen and the verbatim-text check together. Write the tests below with the change, not after it.
4. Run every test and check. Record the actual output, not a summary claim.
5. Report in the shape below. Name anything you could not do or check.

**Verification you must run and evidence you must return.**

- Verbatim-text check: passes on the approved text, fails on an altered copy, blocks when the approved file is missing. Return all three results.
- Disclosure completeness: the full approved text is reachable and readable at 320px, 390px, and desktop width, in each supported language version supplied. Return screenshots on sample data.
- Accessibility checks: keyboard-only completion, visible focus, contrast results per theme, screen reader reading order. Return the results, not an assertion.
- State cases: loading, empty, error, and success each behave as specified above, including the refusal case where the disclosure fails to load and the primary action must not complete.
- Boundary cases on sample data: zero fee, very large fee, longest text version. Return what the customer sees in each.
- A newcomer pass: note where a first-time reader might hesitate, based on the screen alone.

**Report shape.**

- What you built, in plain words, against the goal.
- Files created or changed, with paths, and the build or commit identifier.
- Verification run, with actual results attached.
- Gaps: what you could not do, check, or confirm, and why.
- Risks to the 15 January 2027 date, if any, with options.
- Decisions you need from the coordinator, if any, each naming what it changes.
- Skills or tools used, changed, or skipped, with the risk of each skip.

**Stop rules. Stop and report to the coordinator if:**

- The approved text appears to contain an error, or does not fit any workable layout. You still do not change it.
- The work needs a secret, a one-time code, production access, real customer data, a payment, or an irreversible step.
- The work grows beyond this screen, or needs a shared component change.
- A missing input forces you to invent wording, a fee rule, or a product decision.

---

## Brief 2: Reviewer (third agent, fresh session)

Send this only after the build is frozen. Do not attach the builder's report conclusions or reasoning. Facts and test evidence go in. Verdicts stay out.

**Goal.** Check the frozen fee-disclosure build cold against this brief and report whether it is clean to proceed, needs fixes and a re-review, or is blocked. You are not grading the builder. You are protecting customers and the bank from a disclosure screen that misstates, hides, or truncates legally approved text.

**Ownership.** You own the review only. You do not edit code, fix findings, change wording, or approve launch. Findings go to the coordinator. Fixes belong to the builder. The launch call belongs to the coordinator.

**Inputs the coordinator supplies.**

- This brief, including the rules below.
- The frozen build, named by its identifier: [build or commit], and how to open or run it, with sample-data access only.
- The legally approved text file and its version: [path and version].
- The builder's test list and test results, as evidence to probe, not to trust.
- Open findings from earlier rounds, with their status, if this is not the first round.
- Supported devices, browsers, languages, and themes: [list].

**Rules the build must meet. Check each one with a concrete case.**

1. The rendered disclosure matches the approved text word for word, including punctuation and statement order, in every supported language version supplied. Compare against the approved file itself, not against a screenshot or the builder's claim. Try to make the verbatim-text check fail open: missing file, altered word, reordered statements. It must block every time.
2. The full disclosure is readable before the primary action, at 320px, 390px, and desktop width, with no truncation, no sideways scroll, and nothing essential hidden behind hover, tooltip, or motion.
3. Accessibility holds in practice: keyboard-only completion with visible focus, contrast at least 4.5 to 1 in each theme, targets at least 44px, and screen reader order matching the approved statement order.
4. States behave safely. In particular: when the disclosure fails to load, no partial text is presented as complete and the primary action cannot complete. Loading and empty states do not mislead. Retrying or double-tapping the primary action does not submit twice or record acceptance twice, if acceptance is recorded.
5. Sample fee amounts are formatted consistently, are labelled as sample where a person could mistake them for real, and never contradict amounts in the approved text. Probe zero and very large amounts and the longest text version.
6. No real customer data, secret, or production reference appears anywhere in the build, fixtures, screenshots, or logs. Sample data is clearly invented.
7. The screen does one job: one primary action, plain label, and a first-time reader can say what fee applies and what happens next without help. Run that newcomer pass yourself and record where you hesitated.

Also probe the failure classes this surface touches and say plainly which ones it does not touch or you could not reach: silent partial failure, amounts computed or rounded inconsistently, a retry or race on the primary action, and any path where one customer's disclosure or acceptance could be shown to or recorded against another. A clean scan or a green test suite is a floor, not a verdict. Open the build, run it, and try to break the core journey.

**Severity scale. Use it exactly.**

- Critical: approved text altered, hidden, or truncated in a way a customer could act on; real customer data or a secret exposed; acceptance recorded without the full disclosure shown.
- High: the core journey breaks or gives a wrong result, including a fee amount that contradicts the approved text.
- Medium: a defect with a workaround, or a missing guard.
- Low: cosmetic or small friction.
- Note: recorded, no action now.

**Rounds and exit bar.** This round ends with your verdict. The builder fixes findings at the cause, each with a test that failed before the fix. A fresh round then reviews the new frozen build. The work is clean only when a round finds nothing new above low severity and no high or critical finding from any round remains open. A finding is not closed because a fix was written. It closes when a round confirms it on the new build. If time runs short, report "not finished" with what remains. Never report clean because the date is near.

**Report shape.**

- Verdict first: clean to proceed, fix and re-review, or blocked.
- The exact build identifier you checked, and what you actually opened, ran, and tried.
- Findings by severity, each with place, a concrete case that reproduces it, and status.
- Which rules and failure classes you probed, which the surface does not touch, and which you could not reach.
- What you could not check, named plainly, and what would close each gap.
- Decisions you need from the coordinator, if any. Intent changes are coordinator decisions. You check the build against intent. You do not re-argue intent.

**Stop rules. Stop and report to the coordinator if:**

- No frozen build can be opened, or the build keeps changing under review.
- The review would need a secret, a one-time code, production access, or real customer data.
- A finding forces a wording or behaviour change the coordinator never agreed. That decision is the coordinator's, with legal where wording is concerned.
- You cannot run as a genuinely fresh reviewer, separate from the builder. Say so plainly. A skipped or compromised review reported as done is worse than no review.

---

## Defaults applied, so nothing waits on a reply

- The builder returns a clickable sample-data version for your confirmation before building for real. If you would rather skip that step to protect the date, say so and the builder goes straight to build, with the layout risk recorded as yours.
- At least two review rounds are planned before the launch call. If the calendar only allows one, the second round is dropped only by your recorded decision, never by a delegate.
- No delegate receives production access, real customer data, or secrets at any point, including for debugging. Debugging happens on invented sample data that reproduces the fault.
