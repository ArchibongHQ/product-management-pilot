# Fee-disclosure screen rebuild: coordination plan and agent briefs

You coordinate. One agent family builds, a different one reviews, and neither clears its own work. Three facts govern everything below: the approved disclosure wording cannot change by a single word, the regulator launch date is 15 January 2027, and no real customer data may enter any agent session.

Before dispatch, fill the bracketed slots from your own files: repository and branch, where the approved wording lives, the current screen and flow entry and exit points, the design system or component kit, the test and gate commands, and the preview environment. Those are coordinator inputs, not decisions for either agent to guess. Start a short status file and a decision log before the builder starts, and update the status file whenever the state changes: running, blocked, awaiting you, done, and the evidence behind each claim. Review rounds will otherwise bury the current position.

## What stays with you

- Product scope and taste: what the screen must achieve, what is out of scope, and any trade-off between clarity, layout, and the fixed date.
- The approved wording itself, and legal or compliance sign-off. Agents may flag a clash between the wording and the layout; only you, with compliance, may resolve it, and never by quietly editing the text.
- Supplying the locked wording from its approved source, plus clearly invented sample data. No agent session receives real customer records, production credentials, or production data for testing.
- Accepting or rejecting each review finding, and judging its severity by the harm to a customer, not by the label the reviewer attached.
- Final verification: running, or separately commissioning, the full gate on the finished state, checking test logs rather than summaries, and looking at the running screen yourself at phone and desktop widths.
- Every operational step: pushes to a deploying branch, deploys, promotions, provider or environment settings, secrets, and any migration. Agents hand you each such step as one named command; you run it.
- The go or no-go for launch, the regulator-facing record, stakeholder communication, and the judgement that the stage is done.

## What can be delegated

To the builder: implementation in its own branch or worktree, tests and invented fixtures, documentation lines its change makes false, and a handoff that separates what it built, choices it made where the brief was silent, blockers, and validation actually run with commands, exit codes, counts, skipped tests by name, and full log paths.

To the reviewer: a fresh, read-only pass over a stable snapshot it did not build, reporting what would block or break the release, with evidence you can check by hand.

Neither agent decides scope, edits the approved wording, touches production, or declares the work done. One writer at a time in a tree, and no edits while a review round is running, because a moving subject makes the round worthless.

## Brief 1: builder agent

**Goal.** Rebuild the fee-disclosure screen in [repository, branch] so a retail banking customer in Mumbai can read every fee that applies, in the exact approved wording, and understand what they are agreeing to before they proceed. This feeds a regulator-fixed launch on 15 January 2027, so a screen that is nearly right on the day is a failed launch, not a delay. If part of this brief works against that goal, say so with reasons instead of complying silently.

**Where things stand.** Current screen: [path or route]. Flow entry and exit: [points]. Approved wording source: [file or document reference]. Design kit: [tokens and components location]. Gate command: [command]. Known defects or constraints: [list, or none known].

**Constraints that bind.**

- The disclosure text is legally approved and locked. Render it word for word from the approved source. No paraphrase, shortening, reordering, punctuation tidy-up, or truncation with an ellipsis. If dynamic values such as amounts sit inside the approved wording, use only the placeholders compliance approved, and never invent a fee value.
- No real customer data in code, fixtures, screenshots, logs, or this session. Sample data must be obviously invented and labelled as sample where a person might mistake it for real.
- Build from the existing design kit: its tokens and components only. A screen does not invent its own colours, type sizes, or button styles. Departures need my recorded approval first.
- The customer job is singular: understand the fees, then choose whether to proceed. The primary control must name what pressing it does. A control that cannot act yet is hidden or disabled with the reason shown beside it.
- Long wording must remain fully readable: text scaling, narrow phone width, screen-reader order, visible focus, and contrast all hold. Colour alone never carries meaning. Check both themes if the product has two.
- You do not deploy, push to a deploying branch, change settings or secrets, apply migrations, or read production credentials. Hand me each operational step as one command.

**Traps.** A layout fix that clips, joins, or reflows the locked text into different words is a legal defect, not a styling choice. A test that checks only that a substring appears can pass while the rest of the wording is missing or altered, so pin the whole string. A green summary is not evidence; the runner log and its exit code are.

**Proof required for this handoff.**

- A test that fails if any word of the approved text changes, is dropped, or is duplicated, shown to fail against altered wording and pass against the approved wording.
- End-to-end coverage of the changed journey with invented data, plus the existing pages and functions this screen touches, not only the new code.
- Rendered checks at phone and desktop widths, including long-text and error or empty states, with captures I can inspect.
- The suites you ran, each with command, exit code, counts, skipped tests named, and the full log kept outside the checkout. Name any suite you could not run and the concrete blocker; I will run it or assign it.
- Updated documentation for any line your change made false.

**Scope.** Change only [files or area]. Anything outside that, or any product decision this brief forces, goes in the handoff as a decision for me, kept separate from corrections you can make yourself.

**Added while you build.** I will append dated changes here rather than sending side messages, so this file stays the whole brief.

## Brief 2: reviewer agent

Give this to a fresh session of the third agent family, read-only, with no access to the builder's reasoning, earlier findings, or your argument for the design. Steering produces agreement, not review.

**Context.** A retail bank is rebuilding its fee-disclosure screen for a regulator-fixed launch on 15 January 2027. Binding specifications: [approved wording source, product instructions, design kit]. The disclosure wording is legally approved and must appear word for word. No real customer data may appear anywhere in the change, its fixtures, or its evidence.

**Subject.** The change under review is the version-control range [last released or last cleared commit] to [head], plus any uncommitted files listed here: [paste the range log, diff summary, and status output]. Earlier code is context for interactions; bring it into scope only where this change makes it newly reachable or newly wrong, and say so.

**Usage model and harm lines.** Customers read this screen at the moment of committing to a product or transaction, on phones and desktops, including with text scaling and screen readers. Treat as serious however rare the trigger: a customer proceeding without seeing a fee that applies to them, wording that differs from the approved text in any word, a control that records agreement before the disclosure was readable, real customer data reaching a session, log, or screenshot, or a defect that would miss or breach the regulator date. Cosmetic divergence that the next refresh fixes does not block.

**Ask.** Report what would block or break this release. Read the code; do not build requests against a running system. Label each finding as introduced by this change or pre-existing. For each one, give the literal sequence that triggers it, who performs it, and file and line evidence. A finding that cannot name its trigger will be treated as unproven.

**Format.** A numbered list, ranked by customer and business impact, each item stating the claim, the evidence, and what to change. No praise and no approval verdict; the decision stays with the coordinator.

## How the rounds run

1. Builder hands off. You read the diff yourself, check the test evidence against the logs, and rerun anything the evidence does not cover, including tests the change touched that were skipped or left out.
2. You run the full gate on the finished state and inspect the running screen at both widths before review, so the reviewer spends its round on defects, not on unfinished work.
3. Reviewer runs against that still snapshot. You triage every finding by writing one sentence naming what goes wrong for the customer, who hits it, and how often, before accepting its severity. Verify each claim against the code by hand.
4. Fixes go back to the builder. Every fix is new code, so a fresh review round covers the commits since the previous round, with the full range as context. Repeat until no introduced finding above low severity remains and no high or critical finding of any age is open. Record accepted lows and deferred pre-existing findings with a reason and a revisit trigger, and name them in your launch summary.
5. Offer compliance and yourself a preview of the cleared state, listing flows to try with expected results and naming every suite that did not run, with the reason. Silence is not approval; record the explicit go.
6. After promotion, prove the serving build is the reviewed build by checking for something the change adds and something it removes, then run a write-free smoke check last. Keep the rollback route and the evidence pack, gate logs, review rounds, triage decisions, and sign-offs, ready for the regulator.

Work backwards from 15 January 2027 with the review loop inside the plan, not after it: builder handoff, your gate and visual check, at least two review rounds, fix time, compliance preview, and a freeze before launch. If the date comes under pressure, cut scope around the screen; never cut the exact-wording test, the independent review, or your own final verification.
