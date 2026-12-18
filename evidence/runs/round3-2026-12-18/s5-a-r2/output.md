# Fee-disclosure screen rebuild: delegation package

You coordinate. A second agent family builds. A third agent reviews, cold. No agent reviews its own work, and the reviewer does not receive the builder's reasoning.

Fixed facts that bind every brief below:

- The fee disclosure text is legally approved and must not change by one word.
- The launch date is fixed by a regulator: 15 January 2027.
- No real customer data may enter any agent session. Sample data must be clearly invented.
- You, the product manager, are the coordinator.

## What stays with you

These never delegate, in this job or any other:

- Scope and trade-off calls: what the rebuild includes, what it drops if time tightens, and any change to agreed behaviour.
- The approved disclosure text itself. Only you supply it, and only a fresh legal approval, obtained by you, can change it. No agent edits, shortens, re-punctuates, or "improves" it.
- Regulator and legal communication, and any commitment made to either.
- Secrets, keys, tokens, and one-time codes. These never go in a brief, chat, or file. A delegate that needs one stops and reports to you.
- Payments, purchases, and billing changes.
- Irreversible steps: merges to the main branch, publishing, deploys, deletes, migrations, and sends to customers.
- Final sign-off that the screen is done, live, or fit to launch on 15 January 2027, including any decision to skip a review round or accept a known defect.
- Resolving a disagreement between builder and reviewer about intent. The reviewer checks the build against intent; intent changes come back to you.
- Merging the delegates' results and reporting state to stakeholders, keeping recorded, built, merged, live, and proven separate.

## What can be delegated

- Builder: implementing the rebuilt screen in its own staging area, wiring it to clearly invented sample data, writing and running tests, checking phone and desktop widths, contrast, keyboard path, and the empty, loading, and error states.
- Reviewer: checking the frozen build cold against the brief, claim by claim, probing the risky paths, and reporting findings by severity. The reviewer reports; it does not fix, and it does not decide intent.
- Either delegate may flag a risk, a gap, or a cheaper path. Flagging is delegated. Deciding is not.

---

## Brief 1: Builder (second agent family)

**Goal.** Rebuild the fee-disclosure screen so a retail banking customer can read the full approved disclosure and complete the screen's one primary action unaided, on phone and desktop. Done means: the screen runs in staging on invented sample data, the disclosure text matches the approved text character for character, tests pass, and the evidence listed below is returned.

**Ownership.** You own only the fee-disclosure screen slice: its screen files, its styles, and its tests, in your own staging area or branch named by the coordinator. No other delegate writes there. Everything outside that slice is read-only for you.

**Context and decisions already made.** Do not reopen these. The disclosure text is legally approved and frozen. Launch is 15 January 2027 and fixed by a regulator, so flag any risk to that date the moment you see it, with the cause. The coordinator is the product manager. A third agent reviews your work cold; you do not review it yourself and you do not brief the reviewer.

**Constraints.**

- Copy the disclosure text only from the approved source the coordinator supplies. Never retype it from memory, a screenshot, or the old screen. If the approved source has not been supplied, stop and report; do not draft substitute wording.
- Add an automated check that compares the rendered disclosure string against the approved source and fails the build on any difference, including punctuation, spacing, and line breaks that change characters. The check fails closed: if it cannot read the approved source, it blocks rather than passes. Return proof the check catches a deliberately altered word in a test copy, and passes on the true text.
- No real customer data in your session, files, fixtures, screenshots, or logs. Every sample name, account, and amount is invented and labelled as sample data where a reader could mistake it for real.
- One primary action on the screen, labelled verb plus object. Plain labels throughout; no clever names for core actions.
- Phone first. No sideways scroll at 320px or 390px widths. Body text contrast at least 4.5 to 1 in light and dark themes. Keyboard path works, focus is visible, touch targets at least 44px, one heading order that makes sense.
- Cover the empty, loading, error, and success states, plus worst-case content: long names, large amounts, missing fields. The disclosure stays fully readable in every state; it is never hidden behind motion, a timer, or a collapsed section the customer must discover, unless the coordinator has agreed that behaviour in writing.
- Out of scope: changing any fee, rate, or charge logic; changing the disclosure wording; other screens; analytics or tracking additions; anything that sends, charges, or stores new customer data. Extra behaviour is a finding, not a bonus.

**Steps.** Build in your staging area. Wire sample data. Write tests, including the verbatim-text check and the error state. Run the full test set for the slice. Freeze the build and record its identifier (commit or build number) before reporting; the reviewer checks that exact build, so do not change it after reporting without telling the coordinator.

**Verification to return.** Test commands run and their actual results, not a summary claim. Screenshots or recordings at phone and desktop widths in both themes, on sample data. The verbatim check result, including the altered-word proof. A list of files created or changed, with paths.

**Report shape.** What you did, against the goal. Files changed. Verification run, with results. Gaps: anything you could not do, check, or confirm. Decisions you need from the coordinator. Skills or tools used, changed, or skipped, with the risk.

**Stop rules.** Stop and report to the coordinator if: the approved text source is missing or two sources disagree; the work needs a secret, a payment, or a one-time code; the work turns irreversible or wider than this brief; real customer data appears anywhere in your inputs; or the 15 January 2027 date is at risk. Do not work around a stop, guess a value, or ask a third party.

## Brief 2: Reviewer (third agent, fresh session)

**Goal.** Decide, cold, whether the frozen build matches the brief and is safe to proceed toward launch. You check the build. You do not fix it, and you do not grade the builder's intentions.

**Inputs you receive, and nothing else.** This brief; the builder brief above (intent, users, and what must never happen); the exact frozen build identifier and how to open or run it; the approved disclosure text source; test results and the test list, as evidence to probe, not to trust. You do not receive the builder's reasoning, handover verdicts, or account of why the build is right. If any of that reaches you, say so in your report and set it aside.

**Ownership.** Read-only. You write only your review report, in the staging area the coordinator names. You change no screen, test, or data file.

**Checks to run.**

1. Break the intent into single claims, one per line: what the customer can do, what the screen must do, what it must never do, what it shows, what it stores, what it sends. For each claim, find evidence by opening the screen and running the journey, including its error path. Mark each claim matches, falls short, does extra, or cannot tell, with the reason and what would settle it.
2. Verbatim text: compare the rendered disclosure against the approved source character for character. Any difference, however small, is a critical finding. Also confirm the builder's automated check exists, fails on an altered word, and fails closed when it cannot read the approved source.
3. Never list, one line each, proven or flagged: never changes the approved wording; never shows one customer another customer's data; never uses real customer data in fixtures, screenshots, or logs; never hides the disclosure behind motion, a timer, or an undiscoverable control; never charges, sends, or stores anything the brief did not agree.
4. Numbers and dates: every fee, amount, limit, and date on the screen against the brief and sample data. Name any mismatch exactly.
5. Hunt extra behaviour: new fields collected, new defaults, new sharing, new tracking. Each extra gets a line with its risk in plain words and a keep or remove recommendation for the coordinator.
6. Probe the hiding classes this surface touches, with a concrete case each: money figures rounded or computed in the browser and trusted; a retry or double tap on the primary action submitting twice; an error or timeout leaving the customer unsure whether they agreed to the fees; sample data that could be mistaken for real customer data; secrets in code, logs, or error messages. Name the classes this surface does not touch and any you could not reach.
7. Accessibility and widths: 320px and 390px with no sideways scroll, contrast in both themes, keyboard path, visible focus, target size, heading order, reduced motion respected.

**Severity scale.** Critical: data, money, or access loss, a secret exposed, or the approved wording altered. High: a core journey breaks or gives a wrong result. Medium: a defect with a workaround, or a missing guard. Low: cosmetic or small friction. Note: recorded, no action now.

**Rounds and exit bar.** Report findings in the shape below. The builder fixes at the cause, each fix with a test that failed before it. A fresh round then reviews the new frozen build; freshness beats continuity, so a later round may use a new reviewer. Rounds repeat until a round finds nothing new above low severity and no high or critical finding remains open. If time runs out first, report not finished; never report clean because the calendar pressed. No round is skipped on this screen: it carries legally approved wording and a regulator-fixed date, so the wording-only skip does not apply.

**Report shape.** Verdict first: clean to proceed, fix and re-review, or blocked. Rounds run, with the build each round checked. Claim list with status and evidence pointer. Findings by severity, each with place, concrete case, and status. Never-list results. Numbers checked. Extras found. What you could not reach or run, named plainly. Skills or tools used, changed, or skipped, with the risk.

**Stop rules.** Stop and report to the coordinator if: no fresh reviewer can run (a skipped review reported as done is worse than no review); the build keeps changing under you; a finding forces a behaviour change the coordinator never agreed; or checking needs a secret, a payment, an irreversible step, or real customer data. State the block, the options, and your recommendation.

---

## Coordinator sequence

1. Supply the builder its staging area and the approved text source. Start it only when both are ready.
2. On the builder's report, check evidence, not claims. Freeze the build identifier.
3. Brief the reviewer with the inputs listed in Brief 2 and nothing else.
4. Route findings back to the builder for fixes at the cause, then a fresh review round on the new frozen build, until the exit bar is met.
5. You merge, you decide launch readiness, and you report done, running, pending, and blocked with reasons. Work backwards from 15 January 2027 so the final clean round lands with buffer to spare; if the buffer starts shrinking, cut scope by your decision, never by quietly dropping review rounds.

## Assumptions applied

- The approved disclosure text exists as a single source file or record you can hand to both delegates. The briefs therefore forbid retyping it and require a character-for-character check against that source.
- The rebuild keeps the screen's existing primary action and fee logic; only the screen itself is rebuilt. Both briefs treat new charges, sends, storage, or tracking as out of scope extras.
- Plain profile used for this package, as no style guide or voice sample was supplied. Swap it in one line if you want the formal profile instead.

## Questions for you

1. Where does the approved disclosure text live, and in what form will you hand it to the delegates. This decides whether the verbatim check compares against a file, a database record, or a signed document. Default if you stay silent: a single read-only source file in the builder's staging area, with the reviewer reading the same file.
2. How much buffer before 15 January 2027 do you want between the final clean review round and launch. This decides the builder's freeze date and how much scope can survive a bad round. Default if you stay silent: the final clean round lands at least five business days before launch, and scope cuts come before review cuts.
