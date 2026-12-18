# Fee-disclosure screen rebuild: roles and briefs

You coordinate. A second agent family builds. A third, fresh agent reviews. No agent reviews its own work, and the reviewer does not receive the builder's reasoning.

Fixed facts for both briefs:

- The fee-disclosure text is legally approved and must not change by one word.
- Launch is fixed by the regulator for 15 January 2027.
- No real customer data may enter any agent session. All sample data must be clearly invented and labelled as sample data.
- You, the product manager, are the coordinator and final decision-maker.

Before either brief is sent, fill every bracketed slot. A delegate must not guess a missing path, journey step, approved-text source, or release rule.

## What stays with you

These do not delegate:

- Scope, trade-offs, and any change to the agreed journey.
- Supplying the legally approved text from its source of record, with its version or approval reference.
- Legal and compliance sign-off, and any contact with the regulator.
- Any decision about access to customer data. The default for this rebuild is no access at all.
- Secrets, passwords, tokens, and one-time codes. None belong in a brief, chat, fixture, log, or screenshot.
- Merging, publishing, deploying, and the final go or no-go for the 15 January 2027 launch.
- Resolving a disagreement between builder and reviewer.
- Final sign-off that the work is done, live, or fit to release. Built, reviewed, merged, live, and proven stay separate states in every report to you.

## What can be delegated

Builder, in its own branch or staging area:

- Rebuild the screen inside the named slice only.
- Use the approved text exactly as supplied.
- Build with clearly invented sample data.
- Add tests, run them, and return evidence you can open.

Reviewer, fresh and separate from the builder:

- Check the frozen build against the brief, claim by claim.
- Probe the risky paths, especially any change to the approved words.
- Return findings by severity. The reviewer does not fix the build and does not approve the legal wording.

You then collect both reports, decide any conflict, merge if you choose to, and report done, running, pending, and blocked with reasons.

## Sequence and gates

1. You fill the bracketed slots and send the builder brief.
2. Builder returns a frozen build identifier, changed files, test commands, and actual test results.
3. You send the reviewer brief with the frozen build. Builder conclusions stay out of it.
4. Builder fixes accepted findings at the cause, each with a test that failed before the fix.
5. A fresh review round checks the new frozen build. Repeat until a round finds nothing new above low severity and no high or critical finding remains open.
6. You take the result to legal and compliance sign-off, then make the release call yourself.

Plan backwards from 15 January 2027 and protect time for review rounds and sign-off. If the date comes under pressure, cut scope or escalate to you early. Do not compress the review, skip the exact-text check, or treat a skipped check as done. If no fresh reviewer can run, the work stops and that missing check is reported plainly.

---

## Brief 1: builder agent

Copy from here once the bracketed slots are filled.

### Goal

Rebuild the fee-disclosure screen for [product and journey step] so a retail-bank customer can read the full approved disclosure and complete [primary action, for example continue or go back] without help. Done means the screen matches this brief, the approved text is character-for-character identical to the source supplied, tests pass, and evidence is returned for independent review. Done does not mean merged, live, or approved for release.

### Ownership

- You own only: [exact files, folders, components, or routes].
- Work in: [branch or staging area].
- Read only: [approved-text source, design system, journey spec, existing screen, with paths].
- Do not open, change, or write to: [everything outside the slice, production data, production config, release settings].
- No other agent writes in your staging area while you work.

### Context and decisions already made

- The disclosure text at [source path and version or approval reference] is legally approved. Reproduce it exactly. Do not paraphrase, shorten, correct, re-punctuate, translate, summarise, or improve it.
- Launch is fixed by the regulator for 15 January 2027. That date is not yours to move or trade against quality checks.
- The coordinator is the product manager. A separate fresh agent will review your build. You do not review or approve your own work.
- Decisions in this brief are settled. Do not reopen them. If one cannot be met, stop and report the conflict.

### Constraints

- No real customer data in any session, fixture, screenshot, log, or test. Sample names, account references, and fee amounts must be clearly invented and labelled as sample data. Use rupee amounts only as invented examples where the screen needs them.
- No secrets in chat, briefs, files, fixtures, or logs.
- One primary action on the screen, labelled in plain words as verb plus object. The disclosure must be readable before that action is taken. No pre-ticked consent, no hidden text, no truncation, no ellipsis, and no design that steers the customer past the disclosure.
- Content is visible by default. Motion, if any, never gates reading and respects reduced-motion settings.
- Phone first, then desktop. Check 320px and 390px widths with no sideways scroll and no hidden primary action.
- Accessibility basics: keyboard path, visible focus, real labels, touch targets at least 44px, one sensible heading order, reading order that matches the visual order, and body-text contrast of at least 4.5 to 1 in every theme the app ships.
- Cover the states this screen can reach: loading, error, empty or missing fee data, and success or exit, as they apply to [journey]. A missing fee must never render as zero or as a blank that looks like no fee.
- Test worst-case content: the full approved text at large text size, long invented names, zero, and very large invented amounts.
- Languages: [languages the app already ships]. If the approved text has no approved version in a listed language, stop and report it. Do not translate approved legal text yourself.

### Steps

1. Read the named sources. List the intent claims you will build to, one per line, including the never list below.
2. Write or update tests first for the exact-text claim and the core journey, and watch the exact-text test fail against a deliberately altered copy before trusting it.
3. Build inside your slice only.
4. Run the tests and the checks below. Fix at the cause. Never weaken a test to get green.
5. Freeze the build, record its identifier, and return the report in the shape below. Do not merge, publish, deploy, or contact any third party.

### Never list

- Never change one word, number, or punctuation mark of the approved text.
- Never use real customer data or production credentials.
- Never add fields, tracking, charges, sharing, or consent steps that this brief does not name.
- Never mark the work reviewed, approved, live, or fit to release.

### Verification to run and return

- Exact-text test: rendered disclosure compared character for character against [approved-text source], with the command and actual result.
- Journey test: a newcomer reaches the screen, reads the disclosure, and completes or exits by the primary action, on invented sample data.
- Refusal and failure cases: missing fee data, failed load, and blocked continuation where the journey requires acknowledgement, each showing what the customer sees.
- Layout and access checks: 320px and 390px, desktop, each shipped theme, keyboard only, visible focus, contrast results.
- Full relevant test suite for the slice, with the command and actual result, not a summary claim.

### Report shape

- What you built, in plain words, against the goal.
- Frozen build identifier and how to open or run it.
- Files created or changed, with paths.
- Verification run, with commands and actual results.
- Gaps: anything you could not do, check, or confirm.
- Decisions you need from the coordinator, if any.
- Skills or tools used, changed, or skipped, with the risk of each skip.

### Stop rules

Stop and report to the coordinator, without working around it, if:

- The approved text or its source is missing, unclear, or differs between sources.
- The work needs real customer data, a secret, a payment, or a one-time code.
- The fix would change the approved words, widen the slice, or alter behaviour this brief does not name.
- A step becomes irreversible, or the regulator date looks at risk.

---

## Brief 2: reviewer agent

Copy from here once the bracketed slots are filled. Send the brief, the frozen build, and the evidence. Do not send the builder's report conclusions or reasoning.

### Goal

Decide, cold, whether the frozen build at [build identifier] matches the intent below and is clean to proceed to the coordinator. You check the build. You do not fix it, merge it, approve the legal wording, or sign off release.

### Ownership

- Review only: [exact files, components, routes, or build].
- You may run: [commands and test accounts using invented sample data only].
- Do not change product files. Your only output is the review report.

### Intent to check against

- A retail-bank customer at [journey step] can read the full fee disclosure and complete [primary action] without help.
- The disclosure text matches [approved-text source and version] character for character. One changed word is a finding, however small it looks.
- Launch is fixed by the regulator for 15 January 2027. Time pressure does not lower the bar.
- No real customer data appears anywhere in the build, fixtures, screenshots, or logs. Sample data is clearly invented and labelled.
- One primary action, plain label, disclosure readable before the action, no pre-ticked consent, no truncation or hidden text.
- Phone first: 320px and 390px with no sideways scroll, then desktop. Keyboard path, visible focus, real labels, targets at least 44px, sensible heading and reading order, contrast at least 4.5 to 1 in each shipped theme, reduced motion honoured.
- Loading, error, and missing-fee states never show a blank or zero that could be read as no fee.
- Nothing extra: no new fields, tracking, charges, sharing, defaults, or consent steps beyond the brief.

### Steps

1. Confirm the build is frozen and record its identifier. If the target keeps changing, stop and report that.
2. Break the intent into single claims. For each claim, open the screen, run the journey, or read the code path, and mark it matches, falls short, does extra, or cannot tell, with an evidence pointer a second person can open.
3. Run the exact-text comparison yourself against the approved source. Do not trust the builder's test result. Probe it: confirm the comparison would catch a one-word change.
4. Try to break the core journey: large text, long invented names, zero and very large invented amounts, missing fee data, failed load, keyboard only, small phone width.
5. Hunt the hidden classes this surface touches: money shown rounded, doubled, or in the wrong currency format; a date or deadline in the wrong timezone; sample data that could be mistaken for real data; secrets in code or logs; a retry that duplicates an acknowledgement or submission. Name the classes you probed, the ones this surface does not touch, and the ones you could not reach.
6. Check numbers and words the customer sees against the brief. Numbers and agreed wording drift quietly, so name any mismatch exactly.

### Severity scale

- Critical: data, money, or access loss, a secret exposed, real customer data used, or the approved text altered.
- High: the core journey breaks, or the customer can proceed without the disclosure being readable in full.
- Medium: a defect with a workaround, or a missing guard.
- Low: cosmetic or small friction.
- Note: recorded, no action now.

A pattern of repeated low findings can be one medium. Say so if you see it.

### Report shape

- Verdict first: clean to proceed, fix and re-review, or blocked.
- Build identifier checked, and what you actually opened, ran, and tried.
- Claim list with status and evidence pointer for each claim.
- Findings by severity, each with place, a concrete case, and status. Vague findings will be sent back.
- Never list results, one line each, proven or flagged.
- Extras found, each with its risk and a keep or remove recommendation for the coordinator.
- What you could not reach or run, named plainly.
- Skills or tools used, changed, or skipped, with the risk of each skip.

The exit bar: a later fresh round finds nothing new above low severity, and no high or critical finding from any round remains open. A finding closes only when a fresh round confirms the fix on a new frozen build, not when a fix is merely written.

### Stop rules

Stop and report to the coordinator if the review needs real customer data, a secret, a payment, or a one-time code; if findings force a behaviour change nobody agreed; or if no fresh reviewer can run. Never report a skipped review as done.

---

## Decisions only you can make

Three questions, each with the default that applies if you stay silent:

1. Where is the approved text held, and what is its version or approval reference? Default: neither brief is sent until you supply it, because the builder must not copy the words from an old screen or a chat. A different answer changes only the source path in both briefs, not the exact-text rule.
2. What are the journey step, primary action, shipped languages, and design system for this screen? Default: follow the existing app journey, languages, and design system, phone first, and the builder stops on any language with no approved text. A different answer changes the bracketed slots and the layout checks, not the roles.
3. Who besides you gives legal and compliance sign-off, and who approves release? Default: you hold both, and nothing launches without a named sign-off recorded before 15 January 2027. Naming another approver changes who receives the reviewer verdict, not who coordinates.
