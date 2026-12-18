# Fee-disclosure screen rebuild: who does what, and the two briefs

You coordinate. A second agent family builds. A third agent family reviews, fresh, without seeing the build session or the builder's reasoning. Nothing ships on the builder's word or the reviewer's word alone: you check the evidence, decide what each finding means, run the final checks, and own the go or no-go call for the regulator-fixed launch on 15 January 2027.

Three facts govern everything below, and both briefs carry them in full:

1. The fee disclosure text is legally approved and must not change by one word.
2. The launch date, 15 January 2027, is fixed by the regulator. It does not move to absorb slippage, so the plan protects it with buffer before launch, not hope after it.
3. No real customer data may enter any agent session, yours included. Every sample name, account, amount, and identifier in briefs, fixtures, screenshots, and logs is clearly invented.

## What stays with you, and what can be delegated

### Stays with you (the coordinator)

- **Scope and product judgement.** What the rebuilt screen must do, what it must not do, and how it should read and feel. Agents can propose; you decide. Taste calls come to you as side-by-side specimens in the real design tokens, never as verbal descriptions.
- **The approved text itself.** You supply it from its controlled source, name its version, and confirm the rendered screen matches it. No agent retypes it from memory, paraphrases it, or "tidies" its punctuation.
- **Accepting or rejecting review findings.** The reviewer's severity labels are claims, not verdicts. You check each finding against the code, decide the real harm to a customer, and record the decision.
- **Final verification.** You run the full gate yourself on the exact state that will ship, open the screenshots, and read the rendered disclosure at phone and desktop widths. A builder's passing report is a claim until you have checked its logs or rerun what they do not cover.
- **Operational steps and credentials.** Deploys, promotions, pushes to any branch that reaches customers, production settings, secrets, and any access to real systems stay with you or with named bank staff. Agents prepare each step as one named command; they do not run it.
- **The launch decision.** Go or no-go, the rollback call, and communication with Legal, Compliance, and the regulator's contact point.
- **Status record.** Before the builder starts, open a status file and a log in the repo (or your team's equivalent) and keep them current: what is built, what is reviewed, what is waiting on whom. Review rounds alone will fill your context; the files are what survive.

### Delegated to the builder (second agent family)

- Rebuilding the screen inside the agreed scope, using the bank's existing design system and components.
- Writing and running the tests that prove the screen, including the test that pins the approved text.
- Exercising every existing page and function the change touches, not only the new screen.
- A written handoff: what was built, choices made where the brief was silent, blockers, and the validation actually run, with commands, exit codes, counts, and log paths.

### Delegated to the reviewer (third agent family)

- One fresh, read-only pass over the finished change, looking for what would block or break the launch: wrong or altered disclosure text, a customer seeing another customer's information, a compliance breach, a broken journey, an accessibility failure that stops a customer reading the disclosure.
- Findings as a numbered list with file and line evidence and the exact steps that trigger each one. The reviewer does not fix, approve, or clear anything. Clearing is your call after triage.

### Never delegated to either agent

- Real customer data, in any form, including screenshots, logs, and "just one example".
- Production credentials, deploys, or changes to provider or bank system settings.
- Any change to the approved disclosure wording, however small. If the text cannot fit the design, that is a design problem to bring back to you, not a wording problem to solve quietly.
- Deciding that the work is done.

## Brief 1: for the builder

Send this as a file, not pasted inline. Fill every bracket before sending. Keep a copy in the repo; if a fact changes mid-build, append a dated "Added while you build" section to that file rather than sending a side message, so the brief stays the single record.

---

**Goal.** Rebuild the fee-disclosure screen for [product/channel] so that a retail banking customer in India can read the full fee disclosure, understand what they will be charged, and continue or stop with confidence, before they commit. The screen launches on 15 January 2027, a date fixed by the regulator. The decision this work feeds is the launch go or no-go, so evidence matters as much as code: everything you claim in your handoff must be checkable from logs, diffs, and screenshots.

**Where things stand.** The current screen is at [path/route]. The design system is at [path]; its tokens and components are the only styling source. The legally approved disclosure text is at [controlled source and version identifier]; read it from there, never from this brief, a screenshot, or memory. Known problems with the current screen: [list, with evidence]. Already ruled out: [list, and why].

**Constraints that bind.**

- The disclosure text is legally approved. It must render word for word as approved: same words, same order, same numbers, same punctuation. Line breaks and wrapping may change with screen width; the words may not. Do not shorten, summarise, re-order, translate, or add emphasis inside the approved text. If any part cannot fit the design, stop and report it as a blocker with a screenshot; do not solve it by editing words.
- No real customer data may enter your session. All sample data is invented and must look invented: fictional names, clearly fake account numbers that cannot belong to a real customer, example amounts. If you find real customer data anywhere in the repo, fixtures, or logs, stop, do not copy it into your report, and tell the coordinator where it is.
- Build from the existing design system. Compose its components; do not invent one-off styles on this screen. If a needed component does not exist, add it to the system properly and say so in the handoff.
- The screen must work at a 320px-wide phone viewport and at desktop width, in every theme the product ships, with touch targets of at least 44px, a visible focus ring, and no horizontal scrolling. Colour is never the only signal for any state. The primary action names what pressing it does.
- Every state is designed, not discovered later: loading, empty, error, and the disclosure fully loaded. A blank area while content loads is a defect.
- Long text wraps completely. Nothing in the disclosure is truncated, clamped, or hidden behind a "read more" unless the coordinator has approved that pattern in writing in this brief. [Coordinator: state the approved pattern here, or delete this sentence and keep the ban.]

**Traps.**

- A text assertion can pass while the customer reads something different. CSS transforms, joined words across line breaks in markup, and duplicated hidden copies all do this. Assert the rendered text the customer sees, not only the string in the code.
- A substring check passes even if the approved text sits in dead code that never renders. Pin the whole rendered block, and prove the pin can fail: change one word in a scratch copy, watch the test go red, then restore.
- Screenshots taken with realistic-looking sample data become a data leak the moment they are shared. Invented data only, in every capture.
- Fixing layout by shrinking the disclosure text below the design system's readable floor trades a visual problem for a compliance one. Report it instead.

**Load-bearing claims to check.** Confirm or refute each against the code before building on it, and report what you found: (1) the approved text has exactly one source in the codebase, and this screen reads from it; (2) no other screen, email, or PDF renders the same disclosure from a second copy that this rebuild would leave stale; (3) the screen receives no customer-specific values that would require real data to test. If any claim is false, say so before building, because each one changes the scope.

**Boundaries.** You never deploy, push to a customer-facing branch, change a system or provider setting, read production credentials, or touch real customer data. You make no machine-level changes outside your worktree. Run development tests with invented data only, fix failures before handoff, and name any suite you could not run, with the concrete blocker, as "written, not run" rather than estimating a result. One agent runs suites against shared development data at a time; coordinate the window with the coordinator.

**What stays with the coordinator.** Scope, wording, design taste calls, finding triage, the final gate, deploys, and the launch decision. Where an operational step is needed, write it as one named command for the coordinator to run.

**How it is proved, for this handoff.** Done means: the rebuilt screen in a branch the coordinator can inspect; tests committed with the change, including (a) a test that pins the rendered disclosure to the approved text word for word and fails if one word changes, (b) journey tests for reaching the screen, reading it, continuing, and stopping, and (c) checks at 320px, 360px, and 390px and desktop width showing no horizontal overflow and no clipped text; screenshots at phone and desktop widths in each shipped theme, with invented data; every existing page and function this change touches exercised, not only the new screen; and the handoff below. A test you changed to make it pass is named in the handoff, with the reason.

**Scope.** You may change: [paths]. You may not change: the approved text source, [other paths], or anything outside the worktree. If the right fix lives outside this scope, report it; do not reach for it.

**Handoff you write back.** Branch and base. What you built. Choices where this brief was silent, each with its reason. Where the spec needs correcting. Decisions this brief forced that the coordinator should make. Blockers, stated as blockers. Validation actually run: per suite, the command, its exit code, the counts as the runner printed them, every skipped test by name, and the path of the full log kept outside the checkout. Commands for the coordinator, one per operational step. Anything deferred, and any doc mismatches you noticed but did not cause.

---

## Brief 2: for the reviewer

Send this only after the builder's handoff is in, you have read the diff, run the gate, and looked at the screen yourself. The reviewer is a fresh session from the third agent family: it never saw the build, it is not a resume or fork of the builder, and it works read-only with no connectors and no customer data. Do not include the builder's reasoning, your opinion of the design, earlier findings, or a request for approval. A reviewer told what you hope it will find will find it. Keep the checkout still for the length of the round; nothing merges or changes underneath it.

---

**The product.** [Two sentences: what the product is, who uses this screen, and where the disclosure sits in the journey.] The binding documents are [agent instructions, architecture or design docs]. The approved disclosure text lives at [controlled source and version]; the screen must render it word for word.

**The subject.** Review this range, computed from git, plus the working tree: [paste the commit list, the diff summary, and the file-by-file status]. Code outside the range is context for interactions; bring it into scope only where this change makes it newly reachable or newly wrong, and say so when you do.

**Who uses it, and what stays serious.** Retail banking customers read this screen on phones and desktops before committing to [product/action]. These outcomes stay serious however unlikely the trigger: the disclosure renders with any word, number, or punctuation different from the approved text; a customer sees another customer's information; the disclosure is hidden, truncated, or unreadable at a supported screen width or with assistive technology; the customer can commit without the disclosure having been shown; real customer data appears in code, fixtures, logs, or screenshots; the business is exposed to a regulatory or legal breach. Cosmetic differences that a refresh fixes do not block.

**The ask.** What would block or break this launch. Read the code; do not build requests against a running system, and do not change anything. Label every finding INTRODUCED or PRE-EXISTING. For each finding give the literal sequence that triggers it and who performs it. A finding that cannot name its trigger will be treated as unproven.

**The format.** A numbered list, most likely to bite first. Each item: the claim, file and line evidence, and what to change. Terse. No praise, no approval verdict. If you find nothing that blocks, argue your way there: say what you read, what you expected to find, and why it holds. A short clean round will be treated as a round that did not run.

---

## How you run the loop

1. **Before dispatch.** Confirm the builder's remaining quota or session budget covers the estimate, and that it can run development tests with invented data. If it cannot run a suite, that suite becomes yours, with the fix loop budgeted. Start the status file and log.
2. **While the builder runs.** Do not edit the tree it is building in. Use the time for the launch checklist, Legal and Compliance sign-off routing, and the rollback plan. If a fact changes, append it to the brief file with a date.
3. **When the handoff returns.** Check the disk before believing the report: the branch, the diff, the file times. Read the diff. Check the test evidence: command, exit code, counts, full log, run started after the last edit, skips named. Rerun what the evidence does not cover. Compare the test list before and after; send back any cut the brief did not ask for. Open the screenshots and read the disclosure as a customer would, at phone and desktop widths.
4. **Your checks, then the review.** Run the full gate yourself on the finished state. Look at the screen. Then send Brief 2 to the fresh reviewer and keep the tree still.
5. **Triage every finding yourself.** For each one, write one sentence naming what actually goes wrong for the customer, who hits it, and how often, before you look at the reviewer's severity label. Check the claim against the code, including the cited lines and the INTRODUCED label. A finding about altered disclosure text, another customer's data, or a compliance breach is fixed now whatever its age. A cosmetic finding with a rare trigger is recorded, not chased.
6. **Fixes get a fresh round.** Any fix is new code. Send the fix back to the builder with the finding, rerun the tests it touches, then run a fresh review round on the changed state. Never call the work ready from a round you fixed something after.
7. **Stopping rule.** Stop when a fresh round on the exact shipping state finds no introduced problem above Low and no High or Critical problem of any age. Lows go on your list with a revisit trigger; they do not keep the loop alive. Record pre-existing findings with the reason they are deferred, so the next round does not re-litigate them.
8. **Launch.** Rerun the full gate on the cleared state if anything changed after its last run. Confirm the rendered disclosure against the approved source one final time, yourself, on the surface customers will use. Deploy through the bank's normal route, run a write-free smoke check on the live screen, and keep the rollback step named and ready. Work backwards from 15 January 2027 when you set the internal dates: builder handoff, your checks, review round, fix buffer, code freeze, and sign-offs all land before launch week, because the regulator's date will not absorb a late round.

## Questions for you

1. Where does the legally approved disclosure text live as the controlled source, and what is its version identifier, so both briefs can point at it instead of carrying a copy?
2. Which surfaces must this rebuild cover, for example mobile app, mobile web, desktop web, and in which languages, and is there an approved pattern for long disclosures on small screens, such as scrolling within the screen or a separate full-screen view?
3. Who outside your team must sign off before launch, for example Legal, Compliance, Information Security, and Accessibility, and by what internal dates, working back from 15 January 2027?
4. Who holds deploy authority and production access for the launch, and what is the agreed rollback route if the live screen fails its smoke check?
