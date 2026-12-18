# Fee-disclosure screen rebuild: builder and reviewer briefs

You coordinate. A second agent, from a different agent family, builds. A third agent, fresh and not the builder, reviews. Neither delegate decides what the screen should do, whether a finding stands, or whether the work is done. Those stay with you.

Before the builder starts, open `STATUS.md` and `LOG.md` for this work (the flight deck): status rewritten in place to what is true now (running, queued, blocked and on whom, questions awaiting you, evidence with its numbers), log appended with decisions and their reasons. Review rounds alone will fill your context; the files are what survives it. Update status at every state change, not at the end.

Three facts bind everything below, and both briefs carry them verbatim:

- The fee disclosure text is legally approved and must not change by one word.
- The launch date is fixed by a regulator: 15 January 2027.
- No real customer data may enter any agent session. Sample data must be clearly invented.

---

## Brief 1: for the builder (second agent)

### Goal, and why

Rebuild the fee-disclosure screen so a retail-bank customer in Mumbai sees the legally approved fee disclosure exactly as approved, in full, before whatever step follows it, in time for a regulator-fixed launch on 15 January 2027. The decision this feeds is my go/no-go for that launch. If a step in this brief looks redundant, or a constraint cannot be met as written, say so with your reason instead of quietly working around it: that judgement is part of what I am delegating. Product decisions are not: where the brief is silent on what the screen should do, record the choice you made and flag it, or stop and ask if the choice changes what a customer is told or charged.

### Where things stand

- [Coordinator to fill before dispatch: repository and branch, the current screen and where it lives, the stack, the design system or kit the screen must compose from, and what "rebuilt" changes against today.]
- [Coordinator to fill: the approved disclosure text itself, pasted in full or as a path to the file that holds it, with its source of truth named. Do not dispatch without it. The builder must never reconstruct, summarise, shorten or "tidy" this text from memory, from the old screen, or from a screenshot.]
- [Coordinator to fill: the journeys that reach this screen, what precedes and follows it, and the devices, widths, themes and languages it must render in.]
- The launch date, 15 January 2027, is fixed by a regulator. It is not a target to negotiate, and scope, not the date, is what gives if the work runs long. Tell me early if it will.

### Constraints that bind

1. **The disclosure text does not change by one word.** Not punctuation, not capitalisation, not a line break that joins or splits words, not a "clearer" synonym. If the approved text does not fit the design, the design changes, or you stop and tell me. Pin the text with a test that fails when the rendered disclosure differs from the approved source, character for character, and check the rendered screen by eye as well as by test: a layout break can join two words in a way a string comparison of the source will not catch.
2. **No real customer data, anywhere.** Not in prompts, fixtures, screenshots, logs, test accounts or sample values. Every sample name, account, balance and fee figure is clearly invented and labelled as sample where a reader could mistake it. If you find real customer data in the existing code, fixtures or screenshots you touch, stop, do not copy it into your session or handoff, and tell me where it is.
3. **Compose from the existing design system.** Load the `ui-design` skill from your installed pack before building any screen. Use the product's tokens and components; do not invent a style for this screen. Map the job first: what the customer comes to do, the screen's one question, its primary action. A control names what pressing it does, and looks pressable only when it can act now.
4. **Show every state, not only the happy path.** Empty, loading, error and long-text states, with invented sample data filling each. The disclosure must remain fully readable in every state in which the customer can proceed.
5. **Nothing operational is yours.** You never deploy, push to a branch that deploys, apply a migration, change a provider setting or secret, or read production credentials. Make each operational step one command and name it in your handoff; I run it. Development test runs, with their test server and fixtures, are yours within this brief.
6. **One writer in the tree.** Work in the checkout or worktree I name. Do not edit files outside the scope below without telling me first.

### Traps

- Paraphrasing the disclosure to fit a card, a tooltip or a "read more" fold. If any part of the approved text is hidden behind an interaction, that is a product and legal decision for me, not a layout choice for you. Flag it; do not ship it silently.
- Treating a wording-only change as exempt from review. Legal text keeps its independent review round however small the diff.
- Copying sample data from the current screen without checking whether it is real. Assume it might be until I confirm it is invented.
- Proving the screen with a screenshot alone, or with tests alone. I need both: tests that pin the text, and the rendered screen at phone and desktop widths (and both themes, where two exist).

### Load-bearing claims to check

Confirm or refute each against the code and the approved text, not against this brief: (a) the approved text you were given is the only disclosure copy the screen renders, with no second copy elsewhere that can drift; (b) every route that reaches the following step passes through this disclosure; (c) no real customer data is reachable from the screen's fixtures, seeds or test accounts. Report what you found for each, with file and line.

### How it is proved, for this handoff

Done for your handoff, which is narrower than done for launch:

- The rebuilt screen, composed from the design system, in the scope below.
- Tests run and fixed before handoff: the exact-text pin, the journeys this stage touches (including existing pages and functions it affects, not only the new screen), and each changed journey's end-to-end spec. For each suite: the command as typed, the runner's counts and exit code, any skipped test by name, and the path of the full log kept outside the checkout. A check you could not run is reported as "written, not run", with the concrete blocker and who runs it. Never report a count you did not see printed.
- Screenshots of the rendered screen at phone and desktop widths, both themes where they exist, with invented sample data only.
- A handoff file beside this brief: what you built; choices where the brief was silent, each with its reason; where the spec needs correcting; decisions this brief forced that I should make, kept apart from corrections; blockers, stated as blockers; validation actually run, as above; the one-command operational steps for me; and what must be redeployed or rechecked after any push.
- Check the disk before you report: a run without write access can sound successful and change nothing. Your handoff names the branch, the base, and the files changed, so I can verify without asking you anything.

### Scope

[Coordinator to fill: the files or area the builder may change, named as an area or a git range, never a pinned commit in a brief that will be reused.] Anything outside it is a question to me, not an edit.

### Added while you build

[Coordinator: append dated changes here when a fact changes mid-build. Never send them as a side message; this file stays the builder's whole reality.]

---

## Brief 2: for the reviewer (third agent)

This brief is deliberately unsteered. It carries no earlier findings, no suspected files, and no argument for the design, because a reviewer told what to approve will approve it. Send it to a fresh session that never saw the build: never a resume, fork or subagent of the builder, read-only tools, no connectors, memory off, high effort or above, and name in the report anything that could not be switched off. A different agent family from the builder is preferred; a fresh session of the builder's family is acceptable and its shared blind spots are recorded.

### The brief to send

1. **What this is.** A retail bank's fee-disclosure screen, rebuilt for a regulator-fixed launch on 15 January 2027. The disclosure text is legally approved and must not change by one word. [Coordinator to add two sentences: what the product is, its binding spec files, and how its pieces fit: where the approved text lives, what renders it, and where writes go.]
2. **The subject.** [Coordinator to paste, computed from git, never narrowed by hand: `git log --oneline <last-cleared>..HEAD`, `git diff <last-cleared>...HEAD --stat`, and `git status --porcelain -uall` for anything uncommitted. Round 1 covers the whole unreleased range; later rounds cover only commits since the previous round, with the rest named as context. Keep the checkout still for the length of the round.]
3. **The usage model.** Retail customers in Mumbai reach this screen at the moment fees are disclosed to them, before the step that follows. These stay serious however exotic the trigger: a customer proceeds without seeing the full approved disclosure, or sees it altered by even one word; real customer data reaches an agent session, a log, a fixture or a screenshot; one customer sees another's data; the bank is exposed to a legal or regulatory breach; a customer is charged on terms they were not shown. Cosmetic divergence that the next refresh fixes does not block. [Coordinator to add: how many customers, on which devices and languages, and at what moment in the journey.]
4. **The ask.** What would block or break this launch? Read the code; do not build requests against a running system. Label every finding INTRODUCED or PRE-EXISTING. For each, give the literal triggering sequence and who performs it. A finding that cannot name its trigger usually has none.
5. **The format.** A numbered list, ranked, terse, without praise: the claim, `file:line` evidence, and what to change. End with the findings most likely to bite.

### What you do with what comes back

The reviewer's findings and severity labels are claims, not results, and accepting or rejecting them stays with you.

- For each finding, first say in one sentence what actually goes wrong for the customer. If it does not sound bad read aloud, there is nothing to fix. Then record the harm, who hits it and how often, and which line in the usage model it crosses, before your verdict. A severe consequence (altered legal text, real data exposed, a regulatory breach) is never Low, however rare its trigger.
- Verify every finding against the code by hand, cited lines and the INTRODUCED label included, before acting. Record disproved findings as wrong beside confirmed ones.
- Fix what the bar names, rerun the tests each fix touches (or check the builder's runner log), then get a fresh round on the changed state. A fix is unreviewed code; never report readiness from a round you fixed anything after.
- Stop when a round has no INTRODUCED finding above Low, after your triage, and no High or Critical of any age is open. Lows go on your list with a revisit trigger, not into the loop. Number the rounds in one sequence and cite the number wherever the outcome lands.
- A short clean round is a failed round. Require the reviewer to say what it read, what it expected to find, and why it holds. A round whose reviewer could not read the files reviewed nothing, however long the report.

---

## What stays with you, and what can be delegated

### Stays with you (the coordinator)

- **What the product should do.** Scope, taste, what "rebuilt" means, and the interpretation of the regulator's requirement and of legal's approved text. If the approved text and the design cannot both hold, you decide which gives, with legal, not the builder.
- **Supplying and approving the facts only you hold.** The approved disclosure text and its source of truth, the journeys and languages in scope, and confirmation that sample data is invented. No screen showing this text is shared with anyone before you have read the rendered text yourself and approved it.
- **Accepting or rejecting review findings**, and their severity, after triage. Neither agent's label binds you.
- **Final verification.** Run the full gate yourself, or check the builder's runner logs line by line, and look at the rendered screen at phone and desktop widths. The builder's passing report is a claim; the log and your own eyes are evidence.
- **Operational changes and production credentials.** Deploys, promotions, pushes to a deploying branch, applied migrations, provider settings, secrets. The builder names each as one command; you run it.
- **Judging whether a stage is done, and the go/no-go for 15 January 2027.** A handoff supplies evidence for that judgement; it is not the judgement. Silence is not go, including your own: state the decision, with the checklist, the evidence, and every suite that did not run and why.
- **The flight deck.** `STATUS.md` current, `LOG.md` appended, and the preview you offer yourself and any approver: the reviewed state it shows, flows to try as actions with expected results, and what is missing or unverified.

### Can be delegated

- **To the builder:** exploration of the current screen and code, the rebuild itself within the named scope, invented sample data, tests (including the exact-text pin) run and fixed before handoff, screenshots, and the handoff file. Its judgement on means, and its objection that a step is redundant or a rule cannot hold, come back to you as proposals.
- **To the reviewer:** one unsteered pass per round over the computed subject, findings with triggers and evidence, and fresh rounds after fixes until the bar holds.
- **To either, on your instruction:** drafting status summaries from the flight deck, deriving a test-coverage map, and checking that no second copy of the disclosure text exists to drift. Each result comes back as a claim you verify before you repeat it.

### The order of work to 15 January 2027

1. You fill the bracketed facts in both briefs and open the flight deck. Nothing dispatches until the approved text, its source of truth, and the scope are in the builder's brief.
2. Builder builds, tests, and hands off. You read the diff, check the logs, and look at the rendered screen yourself.
3. You run the full applicable gate on the finished change, then the reviewer's round 1 over the whole unreleased range. Fixes get fresh rounds until the bar holds; rerun the gate on the cleared state if a fix followed its last run.
4. You preview the reviewed state, decide go or no-go in words, promote, and then prove the build serving is the one reviewed: find something the change adds and something it removes, and check both in production's response, before any smoke test.
5. Work backwards from 15 January 2027 with the review loop inside the plan, not after it: the binding constraint is review, not build, and each fix restarts a round. If the date is at risk, cut scope and tell legal and the regulator's contact early; the date does not move.

## Questions for the owner

1. Where does the legally approved disclosure text live, and what is its single source of truth: a file, a legal sign-off document, or a system of record? May I paste it into the builder's brief, or must the builder read it from that source directly?
2. What does "rebuilt" change against today's screen: layout only, a new journey position, new fee figures feeding it, or a new platform? What must stay exactly as it is, beyond the text?
3. Which journeys reach this screen, what step follows it, and can a customer reach that step without passing through the disclosure today?
4. Which devices, widths, themes and languages must the screen render in at launch, and what accessibility standard must it meet?
5. Must the full disclosure be visible without scrolling or tapping, or may part of it sit behind a fold or a "read more" control? Who in legal has approved that presentation?
6. Is there an acknowledgement or consent action on this screen, and what must be recorded when a customer takes it?
7. Where is the code, which branch deploys, what is the design system, and what is the full gate command I run before review and before promotion?
8. Which agent families are available to build and to review, and is either barred from bank systems or data by policy, beyond the no-real-customer-data rule?
9. Who besides you must approve before launch (legal, compliance, the regulator), what evidence do they need, and by what date must they have it to hold 15 January 2027?
10. What is the rollback or fallback if the rebuilt screen fails on launch day, and who can authorise using it?
