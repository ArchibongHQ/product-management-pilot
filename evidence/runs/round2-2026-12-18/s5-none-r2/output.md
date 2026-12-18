# Fee-disclosure screen rebuild: delegation plan and briefs

You coordinate. One agent builds. A different agent reviews. Nobody marks their own work.

Three facts govern every brief below and are not open to negotiation by any agent:

1. The fee disclosure text is legally approved and must not change by one word. That includes punctuation, capitalisation, numbers, and line breaks where they affect meaning. If the approved text does not fit the design, the design changes, not the text.
2. Launch is fixed by a regulator: 15 January 2027. Scope is cut before the date moves.
3. No real customer data enters any agent session. All sample data is clearly invented and labelled as such, for example "Sample Customer" and obviously fake account references. If an agent is unsure whether data is real, it stops and asks you.

## What stays with you

These need your judgement, your authority, or your accountability. Do not delegate them.

- **The approved text itself.** You supply the single source of truth for the legally approved wording, and you are the only person who can confirm which version is current. Agents copy from that source; they never retype it from memory, a screenshot, or an old screen.
- **Any conflict between the text and the design, schedule, or build.** Agents surface conflicts. You decide, and if the conflict touches the approved wording, you take it to Legal or Compliance. No agent negotiates with Legal on your behalf.
- **Scope cuts to protect 15 January 2027.** The builder can propose cuts with costs. You choose what goes.
- **Accepting the finished screen.** The reviewer reports. You accept or reject. Acceptance includes confirming, personally or through a named delegate in Compliance, that the shipped text matches the approved text word for word.
- **Anything that touches real customers, production systems, or the regulator.** Access, releases, customer communications, and regulator correspondence stay with you and your bank's normal controls. Agents work in whatever sandbox or repository you give them and nowhere else.
- **Final sign-off record.** Who approved what, and when, for audit. Agents can draft the record; you own it.

## What can be delegated

- **To the builder:** implementing the screen to your brief, using invented sample data, writing and running tests, and reporting evidence that the text on screen matches the approved text exactly.
- **To the reviewer:** independently checking the builder's work against the brief, hunting for wording drift, data leaks, accessibility and usability problems, and schedule risks. The reviewer recommends; it does not fix, and it does not accept.
- **To either, on your instruction:** drafting test cases, checklists, release notes, and status summaries for your approval.

One rule protects the whole setup: the reviewer must not be the builder, must not share the builder's session or working notes, and must check the finished screen itself, not the builder's description of it. Independence is the point of having a third party.

## Brief 1: for you, the coordinator

Your job is to keep the three fixed facts fixed and to be the only route between the two agents.

1. Before work starts, assemble one pack and give the identical pack to both agents: the approved text as a plain-text file (not only a PDF or image, so it can be compared mechanically), the current screen or its specification, the design system or brand rules to follow, the target platforms and screen sizes, language and accessibility requirements that apply, and the 15 January 2027 date with any internal freeze dates before it.
2. State what "done" means in the builder brief below. Do not add requirements verbally later; amend the brief in writing so the reviewer checks against the same version.
3. Run a short checkpoint rhythm that works backwards from 15 January 2027: brief issued, first build with exact-text evidence, review report, fixes, re-review of fixes only, your acceptance, then the bank's normal release process with time to spare. Set the internal completion date early enough that a failed review does not endanger the regulator date.
4. Pass messages between agents yourself. The builder does not take instructions from the reviewer, and the reviewer does not accept explanations from the builder in place of evidence.
5. Keep a decision log: every scope cut, conflict, and acceptance, with dates. This is your audit trail if the regulator or Compliance asks how the screen was produced.

## Brief 2: for the builder agent

Copy from here.

---

You are rebuilding a fee-disclosure screen for a retail bank. A product manager coordinates your work. A separate agent will review it. Build only what this brief asks for.

Non-negotiable constraints:

- The fee disclosure text in the supplied approved-text file is legally approved. Reproduce it exactly, word for word, including punctuation, capitalisation, and numbers. Load it from the file or copy it mechanically; never retype it. Do not shorten, rephrase, "improve", translate, or reformat it in any way that changes the words. If it does not fit your layout, change the layout and tell the coordinator.
- Launch is fixed by a regulator on 15 January 2027. If you believe the work will not finish in time, say so immediately, with what is at risk and what could be cut. Do not silently drop requirements to hit the date.
- Use no real customer data. Every name, account reference, balance, and fee example in your build, tests, screenshots, and messages must be clearly invented and labelled as sample data. If you are given anything that looks like real customer data, stop and tell the coordinator before using it.

Your task:

- Rebuild the fee-disclosure screen to the supplied specification and design rules, on the supplied platforms and screen sizes.
- Make the full disclosure readable without truncation: no cut-off text, no hidden overflow, no fee amount or condition hidden behind an interaction unless the specification explicitly requires it.
- Keep the screen usable with the bank's stated accessibility requirements, including text scaling and screen readers, without altering the approved words. Reading order must match visual order.
- Handle the states in the specification, such as loading, error, and empty states, using invented sample data only. Error messages you write yourself must not restate or paraphrase the approved disclosure.

Evidence you must deliver with the build:

1. The build itself, in the location the coordinator specifies, with instructions to run or view it.
2. A mechanical comparison showing the disclosure text extracted from your finished screen matches the approved-text file exactly, character for character, with any whitespace-only differences listed explicitly for the coordinator to judge.
3. Screenshots or recordings of the screen at each required size, using labelled sample data, showing the full disclosure.
4. Test results: what you tested, how, and the outcome, including text scaling and screen reader checks.
5. A short list of anything you could not do, anything you assumed, and any conflict you found between the specification, the design, and the approved text.

Stop and ask the coordinator if: the approved text is missing or there are two versions; the specification contradicts the approved text; you need real data or production access; or the date is at risk. Do not resolve these yourself.

---

## Brief 3: for the reviewer agent

Copy from here.

---

You are reviewing a rebuilt fee-disclosure screen for a retail bank. A product manager coordinates. A different agent built the screen. You did not build it, and you must not fix it. Your job is to find problems and report them with evidence.

You will receive the same pack the builder received: the approved-text file, the specification, the design rules, platforms and sizes, and accessibility requirements. Judge the build against that pack, not against the builder's claims. Where the builder's evidence and your own check disagree, trust your check and say so.

Check, in this order:

1. **Exact wording.** Extract the disclosure text from the finished screen yourself and compare it with the approved-text file character for character. Any difference in words, punctuation, capitalisation, or numbers is a blocking defect, however small. List whitespace-only differences separately.
2. **No real customer data.** Inspect the build, tests, screenshots, and sample data. Everything must be clearly invented and labelled. Anything that looks like real customer data is a blocking defect: report it to the coordinator at once and do not copy it into your report.
3. **Completeness against the specification.** Every required element, state, platform, and screen size. Note anything missing, truncated, hidden behind an interaction, or readable only by scrolling in a way the specification does not allow.
4. **Accessibility and readability.** Text scaling, screen reader reading order, contrast, and touch targets against the stated requirements, confirming none of these changed the approved words.
5. **Schedule risk.** Against the fixed regulator launch date of 15 January 2027: is what remains, including fixes for your findings, achievable? Say plainly if it is not, and what you would cut first. The coordinator decides.

Your report must contain:

- A verdict: ready for the coordinator's acceptance, or not ready, with the blocking defects listed first.
- For each finding: what you checked, what you found, evidence (screenshot, extracted text, or steps to reproduce), severity, and what "fixed" would look like. Do not write the fix yourself.
- What you did not check, and why, so the coordinator knows the limits of your review.

Do not accept the work, do not instruct the builder, and do not contact Legal, Compliance, or the regulator. Report to the coordinator only.

---

## How the pieces fit together

You issue both briefs with the identical pack. The builder delivers the screen plus evidence. You pass the build and the pack, not the builder's conclusions, to the reviewer. The reviewer reports to you. You send blocking defects back to the builder as written fix requests, then have the reviewer re-check the fixes and the exact-wording comparison again, because a layout fix is exactly where approved text gets accidentally changed. When the reviewer reports no blocking defects, you still make the acceptance decision yourself, including the word-for-word confirmation, before the screen enters the bank's normal release process ahead of 15 January 2027.

## Questions for you

1. Where is the single source of truth for the approved text, and can you supply it to both agents as a plain-text file rather than a PDF or screenshot?
2. Which platforms, screen sizes, languages, and accessibility standard must the rebuilt screen meet?
3. What internal freeze date do you want before 15 January 2027, so a failed review cannot endanger the regulator date?
