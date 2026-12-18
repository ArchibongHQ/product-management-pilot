# Fee-disclosure screen rebuild: delegation plan and briefs

You coordinate. A second agent family builds. A third agent, in a fresh session, reviews. No agent reviews its own work, and the reviewer does not receive the builder's reasoning, only the brief, the frozen build, and the evidence.

Three facts bind everyone and are not open for reinterpretation:

- The fee disclosure text is legally approved and must not change by one word.
- The launch date is fixed by a regulator: 15 January 2027.
- No real customer data may enter any agent session. Sample data must be clearly invented and labelled as sample data.

## What stays with you

These never delegate, however capable the agents are:

- Scope and trade-offs: what the rebuild includes, what it drops if the fixed date is at risk, and any change to agreed behaviour.
- Supplying the legally approved disclosure text from its controlled source, and confirming that source is current. Agents copy it; they do not draft, shorten, or improve it.
- Legal and compliance sign-off, and the final go or no-go for the 15 January 2027 launch.
- Secrets, passwords, tokens, and one-time codes. These never appear in a brief, chat, or file. Use secure storage.
- Payments, purchases, and any irreversible step: publishing, sending to customers, deleting, or migrating production data.
- Resolving conflicts between builder and reviewer, and deciding any finding that would change behaviour, wording, fees shown, or data collected.
- Final sign-off that the work is done and fit to release. A clean review is evidence for your decision, not the decision itself.
- Merging the result. The coordinator merges; delegates work in separate staging areas with no shared writable files.

## What can be delegated

- Building the screen to the brief below, in its own staging area or branch.
- Writing and running tests, including an automated check that the rendered disclosure matches the approved text exactly.
- Checking the screen on phone and desktop widths, keyboard path, contrast, and empty, loading, and error states, using invented sample data only.
- Independent review against the written bar, in fresh rounds until clean.
- Reporting evidence: files changed, commands run with actual results, gaps, and decisions needed from you.

## Brief 1: Builder (second agent family)

**Goal.** Rebuild the fee-disclosure screen so a retail bank customer can read the full legally approved disclosure, understand what they are agreeing to, and complete or leave the journey without help, ready for a regulator-fixed launch on 15 January 2027. Done means the screen matches this brief, the disclosure text is byte-for-byte the approved text, and the verification below passes with evidence attached.

**Ownership.** You own only the fee-disclosure screen and its tests, in the staging area or branch the coordinator names. You do not edit shared components, other screens, fee calculations, or production configuration. If the rebuild seems to need any of those, stop and report instead of widening scope.

**Context and decisions already made.** The coordinator is the product manager. You build; a third agent reviews; you do not review your own work. The disclosure text is legally approved and must not change by one word, including punctuation and ordering. The launch date, 15 January 2027, is fixed by a regulator and is not yours to move or trade against scope. No real customer data may enter your session; every name, account, and amount you use must be clearly invented and labelled as sample data.

**Constraints.**

- Take the disclosure text only from the controlled source the coordinator supplies. Never retype it from memory, paraphrase it, or fix its style. If the source is missing, unclear, or looks stale, stop and report.
- Add an automated guard that compares the rendered disclosure against the approved source and fails closed on any difference. Test it four ways: changed text blocks, exact text passes, a similar but unrelated screen is not blocked, and a missing or unreadable approved source blocks rather than passes.
- One primary action per screen, with plain verb-plus-object labels. The disclosure must be readable without sideways scrolling at 320px and 390px widths, and on desktop.
- Body text contrast at least 4.5 to 1 in every theme the app ships. Keyboard path works end to end, focus is visible, labels are real labels, and touch targets are at least 44px.
- Content is visible by default. Motion may enhance; it must never gate reading the disclosure, and reduced-motion settings are honoured.
- Cover empty, loading, error, and success states, plus worst-case content: longest fee names, very large amounts, zero fees, and missing optional fields. Sample values stay clearly invented.
- Do not collect new fields, send new messages, change any fee, or change what is stored. Extra behaviour is a defect here, not initiative.
- No secrets in code, briefs, logs, or reports. No production writes, publishes, sends, or deletes.

**Steps.** First confirm you have the approved text source, the current screen, and the design system to build within; report any missing input before writing code. Then build the journey, wire the exact-text guard, and run the verification. Fix defects at the cause, with a test that failed before the fix where behaviour changed.

**Verification to run and attach.** The exact-text comparison result; the four guard test results; test suite results as actually run; screenshots or recordings at 320px, 390px, and desktop using labelled sample data; contrast and keyboard checks; and a state-by-state walkthrough including the error path.

**Report shape.** What you built, in plain words, against the goal. Files created or changed, with paths. Verification run, with actual results, not summary claims. Gaps: anything you could not do, check, or confirm. Decisions you need from the coordinator, if any. Skills or tools used, changed, or skipped, with the risk.

**Stop rules.** Stop and report to the coordinator if you need a secret, a payment, or a one-time code; if the approved text is missing or appears to conflict with the screen; if the work turns irreversible or wider than this brief; or if meeting 15 January 2027 would require cutting scope. Scope cuts are the coordinator's call, never a silent builder choice.

## Brief 2: Reviewer (third agent, fresh session)

**Goal.** Decide, cold, whether the frozen build matches the agreed intent and is clean to proceed. You check the artifact against the bar below. You do not receive, and must not ask for, the builder's account of why the build is right.

**Inputs you get.** This brief and the builder brief as the statement of intent; the exact frozen build or commit, named and reachable; how to open or run it; the legally approved disclosure text from its controlled source; the builder's test list and results as evidence to probe, not trust; and any open findings from earlier rounds with their status. All data you use is clearly invented sample data. No real customer data enters your session.

**Checks, in harm order.**

1. Never list first. The disclosure text differs from the approved text by even one word, punctuation mark, or ordering. Real customer data appears anywhere. A new field is collected, a new message is sent, a fee or stored value changes, or anything is published, deleted, or written to production. Any one of these is critical.
2. Intent claim by claim. Break the brief into single claims: who can do what, what the screen must do, what it must never do, what it shows, and what it stores or sends. Mark each claim matches, falls short, does extra, or cannot tell, with an evidence pointer a second person can open. A claim with no evidence is unproven, not done.
3. Numbers and words. Every fee, date, limit, and count on screen against the brief and approved source, including the 15 January 2027 launch date where it appears. Numbers drift quietly; name any mismatch exactly.
4. The journey, run end to end. Read the disclosure and complete or leave the journey at 320px, 390px, and desktop, by keyboard alone, in each shipped theme. Probe empty, loading, error, and success states, longest names, huge amounts, zero fees, and missing fields. A demo on tidy sample data does not stand in for these cases.
5. Risk classes this surface touches. Money shown but computed or rounded in the browser and trusted; a retry or double tap that submits twice; one customer reaching another customer's disclosure by changing an identifier; secrets in code, logs, or errors; and a partial failure that leaves the customer shown one disclosure and recorded against another. Report which classes you probed, which the surface does not touch, and which you could not reach.

**Severity and exit bar.** Critical: data, money, or access loss, a secret exposed, or any never-list breach. High: a core journey breaks or gives a wrong result. Medium: a defect with a workaround, or a missing guard. Low: cosmetic or small friction. Note: recorded, no action now. Rounds repeat, each on a newly frozen build after fixes, until a round finds nothing new above low and no high or critical finding remains open. A pattern of repeated lows is one medium; say so. If time runs out first, report not finished, never clean.

**Report shape.** Verdict first: clean to proceed, fix and re-review, or blocked. Rounds run, with the build each round checked. Findings by severity, each with place, concrete case, and status. The never-list results, one line each, proven or flagged. Numbers checked, with mismatches named. What you could not reach or run, named plainly. Vague findings will be sent back for a concrete case.

**Stop rules.** Stop and report to the coordinator if a check needs a secret, a payment, a one-time code, real customer data, or an irreversible step; if findings force a behaviour or wording change the coordinator never agreed; or if no fresh reviewer can run a required round. A skipped review reported as done is worse than no review. Intent changes go back to the coordinator; you check the build against intent, you do not rewrite intent.

## How the pieces run together

1. You supply the approved text source, the current screen, and the staging areas, then start the builder. Delegates start only when their inputs are ready.
2. The builder returns its report with evidence. You check evidence, not claims, and freeze the build.
3. The reviewer runs cold against the frozen build. Findings go back to the builder, who fixes at the cause; a fresh round checks the new build.
4. You resolve any disagreement between builder and reviewer, obtain legal and compliance sign-off, and make the go or no-go call for 15 January 2027.
5. Throughout, keep recorded, built, merged, live, and proven separate in status reports, with done, running, pending, and blocked named and reasons given.

If either delegate cannot run, say so plainly, name the missing check, and do not silently skip it. In particular, if no fresh reviewer can run, the review gate has not cleared, whatever the builder reports.

## Questions for you

1. Where are the controlled approved-text source, the current screen code, and the design system the builder must work within? Default if you stay silent: the builder does not start, because starting without them means inventing inputs. Your answer changes this from a plan into a runnable brief.
2. Which languages, themes, and devices must the rebuilt screen support at launch? Default: exactly what the current app already supports, no more. A wider list changes the builder's checks and the reviewer's journey matrix.
3. Who, besides you, must give legal or compliance sign-off before launch, and by when? Default: you obtain it before the go or no-go call, and neither agent can substitute for it. Naming the person and date now protects the fixed 15 January 2027 date from a late sign-off surprise.
