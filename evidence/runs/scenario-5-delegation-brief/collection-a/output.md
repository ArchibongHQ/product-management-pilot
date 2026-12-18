# Fee-disclosure screen rebuild: delegation briefs

Coordinator: you, the product manager at a retail bank in Mumbai.
Builder: a second agent family. Reviewer: a third agent, in a fresh
session. No agent reviews its own work. Neither delegate starts until
the owner-supplied items in the questions at the end are filled in.
Nothing below invents the screen, the fees, or the approved wording.

Facts in force, from the owner:

- The fee disclosure text is legally approved and must not change by
  one word.
- The launch date is fixed by a regulator: 15 January 2027.
- No real customer data may enter any agent session. Sample data must
  be clearly invented.
- You coordinate. A second agent family builds. A third reviews.

## Brief 1: Builder (second agent family)

Role: builder. You make the change. You do not review it, approve it,
merge it, deploy it, or declare it fit to launch.

1. **Goal.** Rebuild the fee-disclosure screen to the coordinator's
   supplied journey and design inputs, so a customer can read the
   full disclosure and complete the one primary action the
   coordinator names. Done means: the screen works end to end on
   clearly invented sample data, the approved text is character for
   character identical to the legally approved source, tests pass,
   and your report carries the evidence. Done does not mean live.
2. **Ownership.** Only the files, branch, and staging area the
   coordinator assigns to you in writing before you start. No other
   delegate writes there. If no slice is assigned, stop and ask.
3. **Context.** Retail bank, Mumbai. Launch is fixed by a regulator
   at 15 January 2027. That date informs urgency. It never waives a
   check, a test, or the review.
4. **Constraints, stated in full.**
   - The legally approved disclosure text must not change by one
     word. Take it only from the approved source the coordinator
     supplies, with its version named. Do not retype it from memory,
     shorten it, reflow it in a way that changes wording or order,
     or "improve" it. If the source is missing or two versions
     disagree, stop.
   - No real customer data in your session, code, fixtures,
     screenshots, logs, or report. Every sample value is invented
     and labelled as sample. If you are handed anything that looks
     like real customer data, stop, do not copy it onward, and tell
     the coordinator.
   - No secrets, passwords, tokens, or one-time codes in chat,
     briefs, code, or logs. If the work needs one, stop for the
     coordinator.
   - Add nothing unagreed: no new field collected, fee, charge,
     default, message, tracking, or sharing. Extra behaviour is a
     defect, however useful it looks.
   - Out of scope unless the coordinator adds it in writing: the
     disclosure wording, fee amounts or policy, other screens,
     production data, deployment, and any customer communication.
5. **Steps.** (a) Restate the journey and states back to the
   coordinator before building: entry, reading, primary action,
   empty, loading, error, and success. Wait for the coordinator to
   confirm the clickable journey or its written equivalent before
   the real build. (b) Build phone first, then desktop, in the
   bank's supplied design system. Plain labels, one primary action,
   content visible by default, motion never gates reading.
   (c) Meet accessibility basics: keyboard path, visible focus,
   real labels, targets at least 44px, one sensible heading order,
   body text contrast at least 4.5 to 1, reduced motion honoured,
   no sideways scroll at 320px and 390px. (d) Derive tests from
   intent and harm, and land them with the change: the approved
   text matches exactly, and a test that alters one word fails;
   long text, empty and missing values, huge and zero amounts on
   invented data; error and refusal paths; the primary action
   cannot proceed on an unread or missing disclosure if the
   coordinator's journey says so. (e) Add a guard that fails closed:
   if the rendered disclosure differs from the approved source, or
   the source cannot be read, the check blocks rather than passes.
   Test it four ways: changed text blocks, approved text passes,
   a similar safe change passes, and a broken or missing check
   blocks. Never weaken the guard to get green.
6. **Verification.** Run the tests and the guard. Open the screen
   yourself on invented data at phone and desktop widths, in each
   theme the coordinator names, and walk the journey to its end,
   including the error path. Return actual results, not claims.
7. **Report shape.** What you did against the goal; files created
   or changed with paths; the frozen build identifier for review;
   verification run with actual results; screenshots only on
   invented data; gaps you could not check; decisions you need;
   skills or tools used, changed, or skipped, with the risk. Keep
   recorded, built, merged, live, and proven separate.
8. **Stop rules.** Stop and report to the coordinator if: the
   approved text or its version is unclear; real customer data, a
   secret, a payment, or a one-time code is needed; the work turns
   irreversible or wider than this brief; a fee, date, or number
   disagrees between sources; or the fixed date pressures you to
   skip a check. Do not work around a pause or guess a value.

## Brief 2: Reviewer (third agent, fresh session)

Role: reviewer. You check the finished build cold. You do not fix
it, and you do not sign it off for launch.

1. **Goal.** Give a verdict on one frozen build: clean to proceed,
   fix and re-review, or blocked. Done means every claim below is
   marked with evidence a second person can open.
2. **Ownership.** Read-only access to the frozen build the
   coordinator names, plus your own report. You write no product
   files. The builder writes nothing while you review.
3. **Context you receive, and what you must not.** You receive this
   brief, the coordinator's intent and journey, the legally
   approved text source with its version, how to run the build on
   invented sample data, and the builder's test list and results as
   evidence to probe, not trust. You do not receive the builder's
   reasoning or its account of why the build is right. If it reaches
   you, say so in your report and set it aside.
4. **Constraints.** Same hard rules as the builder: the disclosure
   text must not change by one word; no real customer data may
   enter your session, so use only clearly invented sample data and
   stop if offered anything else; no secrets or one-time codes;
   the 15 January 2027 date never converts an unfinished review
   into a clean one. If no fresh reviewer can run, the coordinator
   reports the check missing. A skipped review is never reported
   as done.
5. **Steps.** (a) Break the intent into single claims: who can do
   what, what the screen must do, what it must never do, what it
   shows, stores, or sends. (b) For each claim, open the screen,
   run the journey including error paths, and mark it matches,
   falls short, does extra, or cannot tell, with the reason and
   what would settle it. (c) Check the never list first: approved
   text altered in any word, punctuation, or order; real customer
   data present anywhere; an unagreed field, fee, charge, default,
   message, or tracking added; the primary action reachable in a
   way the journey forbids. Prove each never, or flag it.
   (d) Compare the rendered disclosure character for character
   against the coordinator's approved source, not the builder's
   copy, and confirm the guard blocks a one-word change and blocks
   when its check is broken. (e) Check every number, fee, and date
   on screen against the brief. Numbers drift quietly. (f) Check
   phone and desktop widths, contrast, keyboard path, focus,
   labels, target size, heading order, and reduced motion.
   (g) Probe the builder's tests: would breaking the text, a fee,
   or the primary action turn a test red? A claim with no case is
   unproven.
6. **Severity and exit bar.** Critical: a never happens, or data,
   money, access, or a secret is exposed. High: a core journey
   breaks or gives a wrong result. Medium: a defect with a
   workaround, or a missing guard. Low: cosmetic. Note: recorded,
   no action now. The builder fixes findings at the cause, each
   fix with a test that failed before it. A fresh round then
   reviews the new frozen build. Rounds repeat until a round finds
   nothing new above low and no high or critical finding is open.
   A pattern of lows can be one medium. Say so. No wording-only
   skip applies here, because the wording is legally fixed.
7. **Report shape.** Verdict first. Build identifier and rounds
   run. Claim list with status and evidence pointer. Never list,
   one line each, proven or flagged. Numbers checked, mismatches
   named exactly. Findings by severity, each with place, concrete
   case, and status. What you actually opened, ran, and tried, and
   the surfaces you could not reach. Skills or tools used, changed,
   or skipped, with the risk.
8. **Stop rules.** Stop and report if the build keeps changing
   under you, the approved source is missing or disputed, real
   customer data or a secret is needed, or a finding forces a
   behaviour change nobody agreed. Intent changes go back to the
   coordinator, never settled between builder and reviewer.

## What stays with you, and what can be delegated

Stays with you, the owner and coordinator, every time:

- Scope and trade-offs: what the rebuild includes, what it drops,
  and what gives if the fixed date and quality collide.
- The disclosure text: supplying the approved source and version,
  and any change to it, which needs fresh legal approval. No agent
  edits, waives, or re-approves a word of it.
- The launch call: go or no-go on the evidence, any waiver with
  its risk named in writing, and final sign-off that the screen is
  fit to release. The regulator's date informs the call. It never
  makes it.
- Irreversible and outward steps: merge, deploy, publish, send,
  delete, migrate, and any customer or regulator communication.
- Secrets, one-time codes, payments, and access to real customer
  data. None of these enter a brief or an agent session.
- Resolving builder and reviewer disagreement, merging results,
  and reporting done, running, pending, and blocked with reasons.

Can be delegated, inside the briefs above:

- To the builder: building the screen in its assigned slice,
  deriving and landing tests, wiring the fail-closed text guard,
  and returning evidence. Not its own review or sign-off.
- To the reviewer: the cold claim-by-claim check, severity
  findings, and the clean or not-clean verdict. Not fixes, not
  launch approval.
- To either, as proposals for your decision only: journey options,
  layout options within the design system, test cases, and risks
  spotted. A proposal is not a decision until you make it one.

## Questions for the owner

1. Where is the legally approved disclosure text, what is its exact
   version, and who confirms it is the current approved version?
2. Which channel and journey is this screen in, what comes before
   and after it, and what is the one primary action?
3. What is wrong with the current screen, and what must the rebuild
   change or preserve beyond the fixed text?
4. Which design system, themes, languages, devices, and
   accessibility standard must the screen meet?
5. Which fee values and cases should the clearly invented sample
   data cover, including zero, maximum, and missing values?
6. What are the builder's assigned files, branch, and staging area,
   and how does the reviewer run the frozen build?
7. Which agent families will build and review, and what time or
   token budget applies to each?
8. What are the checkpoint dates before 15 January 2027 for journey
   confirmation, build freeze, review rounds, and your go or no-go?
9. Who besides you must approve before launch, for example legal,
   compliance, or risk, and on what evidence?
10. What is the rollback trigger and plan if the launched screen
    misbehaves, and who may order it?
