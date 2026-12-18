# Fee-disclosure screen rebuild: who does what, and the two briefs

You coordinate. A second agent family builds. A third agent, in a fresh session that never saw the build, reviews. Nobody who wrote the code clears it.

Three facts bind everyone and are not up for renegotiation in either brief:

1. The disclosure wording is legally approved. It must appear exactly as approved, word for word, including punctuation and numbers. Nobody paraphrases, shortens, "improves", or reflows it into different sentences.
2. Launch is fixed by the regulator for 15 January 2027. Work is planned backwards from that date, with review and fix rounds inside the plan, not squeezed after it.
3. No real customer data enters any agent session. Every example, screenshot, test fixture, and log uses clearly invented sample data, labelled as sample where a person might mistake it for real.

## What stays with you

These are yours because they need product judgement, legal accountability, or access an agent should not hold:

- **Scope and meaning.** What the screen must do, what is out of scope, and how you interpret any ambiguity in the requirement. If the builder finds the brief silent or contradictory on something that changes what customers see or agree to, that decision comes back to you, in writing, before it is built.
- **The approved text itself.** Supplying the single authoritative copy, confirming its version, and getting any change re-approved by Legal. Agents treat your copy as read-only input. If the text must change, that is a legal decision first and a build task second.
- **Taste and visual sign-off.** Judging the rebuilt screen on a real phone and desktop, in each theme the product ships, and approving or rejecting how it looks and reads. Agents can show you specimens side by side; the choice is yours.
- **Accepting or rejecting review findings.** The reviewer reports claims with evidence. You check each one against the code and the screen, decide its real severity by what would happen to a customer, and record the decision. A severity label from any agent is an opinion to verify, not a verdict.
- **Anything operational.** Merging to a branch that deploys, releasing, production settings, credentials, and access to live systems stay with you. Agents hand you exact commands where a step can be made one command; you run them.
- **Final verification and the go or no-go call.** You run, or personally inspect the logged output of, the full test gate and the smoke check on the surface customers will use. You decide the screen is done. A builder's report is evidence for that decision, never the decision itself.
- **The regulator-facing record.** What was disclosed, from when, and the evidence that the shipped screen matched the approved text on launch day. Agents can assemble the pack; you own its accuracy.

## What can be delegated

- **To the builder:** exploring the current screen and code, rebuilding the screen inside the existing design system, wiring it to invented sample data, writing and running tests, checking every existing page and flow the change touches, and reporting back with evidence.
- **To the reviewer:** reading the finished change cold, hunting for what would block or break the launch, and reporting numbered findings with file and line evidence and the exact steps that trigger each one. The reviewer changes nothing.
- **To either, within their brief:** flagging that a step is unnecessary, that the brief contradicts itself, or that a simpler approach meets the goal. That judgement is part of what you are delegating. Product decisions inside those flags still return to you.

What never delegates, even if an agent offers: changing the approved wording, using real customer data "just to check", approving its own work, or shipping.

## Before the builder starts

Start a simple status file and log in the repository, and keep them current yourself: current state, decisions made, review rounds and their outcomes, what is waiting on whom. Review rounds alone will fill your context, and the status file is what lets a fresh session, or you after a break, pick this up without guessing. Do not edit files in the tree while the builder is working in it.

---

## Brief 1: to the builder (second agent family)

**Goal.** Rebuild the fee-disclosure screen so a retail bank customer in Mumbai can read the full approved disclosure, understand what they are agreeing to, and complete the flow without confusion, ready for the fixed launch on 15 January 2027. The decision your work feeds is my go or no-go for that launch, so surface anything that would change that call rather than quietly working around it.

**Binding constraints.**

- The disclosure text I supply is legally approved and read-only. Reproduce it exactly. Do not edit, shorten, summarise, reorder, or split it in a way that changes reading order for assistive technology. If it does not fit the design, change the design, not the text, and tell me.
- No real customer data in your session, code, tests, screenshots, or logs. Invent sample data and make it obviously invented.
- Build inside the product's existing design system: its tokens and components. Do not invent one-off styles for this screen. If a component you need does not exist, extend the shared kit properly or flag it to me; do not fork a private copy.
- You do not merge, deploy, touch production settings, or handle credentials. Where a step I must run can be one command, write that command in your handoff.
- Work only in your assigned branch or worktree. If another writer is active, you each get separate worktrees; never two writers in one tree.

**Traps a smart newcomer would walk into.**

- Responsive layout quietly truncating, clipping, or hiding part of the disclosure on small screens, large text settings, or in one theme. The full text must be reachable and readable at phone and desktop widths, at enlarged text sizes, and in every shipped theme.
- Line breaks or markup joining or splitting words so the rendered text differs from the approved text even though the source looks right. Check the rendered screen, not only the code.
- Dynamic values, such as amounts or dates, being formatted differently from what the approved text assumes. If any value inside the disclosure is filled in at runtime, flag exactly which values, and how each is formatted, in your handoff.
- A control that looks pressable but does nothing yet, or whose label does not say what pressing it does. Every control on the screen either works or is absent, and its label names its action.
- Fixing only your screen while breaking a neighbouring flow that shares its components. Exercise every existing page and function this change touches, including tests that read files you move or split.

**Proof I need back.**

- A test that pins the rendered disclosure to the approved text and fails if a single word changes. Show me it failing when you deliberately alter a word, then passing on the real text.
- The commands you ran, the test runner's own counts, and where the full log is. Name any skipped tests and why. "Tests pass" without the log is a claim I will send back.
- Screenshots of the finished screen at phone and desktop widths, in each theme, using invented sample data, including the longest realistic disclosure the screen must hold and an enlarged-text view.
- An accessibility check: reading order, focus order, contrast, and that nothing essential is conveyed by colour alone.
- A handoff note covering: what you built, choices you made where this brief was silent, anything in the brief you believe is wrong or unnecessary and why, blockers, checks you wrote but could not run and who should run them, and the exact commands for me.

If the brief and reality disagree, say so in the handoff and, where the disagreement changes what customers see, stop and ask me before building that part.

---

## Brief 2: to the reviewer (third agent, fresh session)

**Isolation.** You did not build this and must not inherit the builder's view of it. Start from the repository and this brief alone: no builder conversation, no earlier findings, no argument for the design. Read-only tools only. You change nothing; you report.

**The product in brief.** A retail bank's fee-disclosure screen, rebuilt for a regulator-fixed launch on 15 January 2027. The disclosure wording is legally approved and must match the approved copy exactly. No real customer data may appear anywhere in the change, its tests, or its evidence; sample data must be clearly invented.

**The subject.** I will give you the exact range to review, computed from version control: the commits since the last cleared state, plus any uncommitted work, file by file. Review that whole range, not a description of it. Earlier code is context; bring it into scope only where this change makes it newly reachable or newly wrong, and say so when you do. Note anything in the working tree that does not belong.

**What stays serious however unlikely the trigger.** A customer seeing disclosure wording that differs in any word from the approved text. Part of the disclosure being hidden, clipped, or unreachable on a supported screen size, text size, or theme. A customer being able to proceed without the disclosure having been presented. Real customer data appearing in code, tests, fixtures, screenshots, or logs. The screen stating a fee, date, or condition the approved text does not state. Any of these is a launch blocker even if it needs an unusual sequence to reach.

**What I am asking.** What would block or break this launch? Read the code and the rendered result; do not build requests against a live system. Label every finding INTRODUCED by this change or PRE-EXISTING. For each finding give the literal sequence of steps that triggers it and who performs them. A finding that cannot name its trigger probably has none.

**Report shape.** A numbered list, ranked with the most likely to bite first. Each item: the claim, file and line evidence, the triggering sequence, and what to change. No praise, no approval verdict; I decide. Also state what you read, what you expected to find, and why the rest holds, so a clean round argues its way there rather than asserting it. A short clean report with no evidence of reading counts as a failed round and will be rerun.

---

## How the loop runs

1. Builder hands back. You read the diff yourself, check the disk actually changed, and inspect the test logs before believing any of it. Rerun the tests the change added or touched, and anything the logs do not cover.
2. You check the running screen yourself at phone and desktop widths and in each theme. The builder's screenshots support this look; they do not replace it.
3. Reviewer runs on the still, unchanged tree. Nobody edits the subject during the round.
4. You triage every finding yourself: one sentence on what actually goes wrong for the customer, who hits it and how often, then your verdict. Fix what blocks launch, whatever its age. Record minor findings with a reason and a trigger to revisit them instead of fixing them inside the loop.
5. Every fix is new, unreviewed code. It gets a fresh review round on the changed state, and the tests it touches are rerun. You never declare readiness from a round after which anything was fixed.
6. Stop when a fresh round finds nothing introduced above minor, and nothing serious of any age is open. Then you run the full gate yourself, assemble the launch record, and make the go or no-go call.

Plan the calendar backwards from 15 January 2027 with at least two full review-and-fix cycles and your own sign-off inside it. If the builder's first handoff slips, cut scope that is not the disclosure itself; the date and the wording do not move.

## Questions for you

1. Where is the single authoritative copy of the approved disclosure text, and which version is current?
2. Which surfaces must carry the rebuilt screen at launch, for example app, web, or both, and in which languages?
3. Does any value inside the disclosure get filled in at runtime, such as an amount or date, and who owns the formatting rules for those values?
4. Who besides you must sign off before launch, for example Legal or Compliance, and what evidence do they need to see?
