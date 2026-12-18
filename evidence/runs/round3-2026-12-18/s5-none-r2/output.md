# Fee-disclosure screen rebuild: briefs and delegation plan

You coordinate. A second agent family builds. A third agent reviews. The split below keeps legal, regulatory, and launch accountability with you, and delegates everything that can be checked against a written rule.

## Fixed facts that govern all three roles

- The fee disclosure text is legally approved and must not change by one word. That includes wording, punctuation, numbers, order, and any headings or footnotes inside the approved text. No paraphrase, no summary, no shortening for space, no translation, and no helpful rewording for clarity.
- The launch date is fixed by a regulator: 15 January 2027. It is not a target to negotiate. Work plans backwards from that date, with review and fix time protected before it.
- No real customer data may enter any agent session. Every name, account number, balance, fee example, and transaction in screens, tests, screenshots, and messages must be clearly invented sample data.
- You are the coordinator and product manager. The builder and the reviewer are separate agents, and the reviewer must not be the builder checking its own work.

## What stays with you

These cannot be delegated, because an agent cannot carry the accountability for them:

1. **Supplying the approved text.** You provide the legally approved disclosure from its approved source, exactly as approved, and you confirm that the copy handed to the builder is the current approved version. Neither agent may source, reconstruct, or guess this text.
2. **Any change to the approved text.** If the text does not fit, reads badly on a small screen, or appears to contain an error, the builder stops and reports it to you. Only you can take it back to Legal or Compliance. No agent edits it, even to fix a typo.
3. **Scope and priority calls.** What the screen must do beyond showing the disclosure, what is cut if time runs short, and what counts as good enough to launch. Agents can propose cuts with consequences; you decide.
4. **Regulatory and launch decisions.** Readiness to launch on 15 January 2027, any communication with the regulator, and any decision to delay, phase, or roll back.
5. **Accepting risk.** Signing off known defects, accessibility gaps, or device coverage limits that remain at launch.
6. **Access and data decisions.** Who and what gets access to code, environments, and design files, and confirming that only invented sample data is in play.
7. **Final acceptance.** The reviewer reports evidence. You decide whether the screen is accepted.

## What can be delegated

- **To the builder:** implementing the screen to the brief below, wiring it into the existing flow, writing and running tests, checking the disclosure renders word for word, and reporting blockers early with options.
- **To the reviewer:** independently checking the built screen against the brief and the approved text, testing edge cases, and reporting defects with evidence and severity. The reviewer does not fix code.
- **To either agent, for your approval:** draft test cases, a device and screen-size checklist, a cut list if the date is at risk, and a launch-day verification checklist.

Rule of thumb: if a task can be judged pass or fail against a written rule, delegate it. If it needs a judgement about law, regulation, customer harm, or launch risk, it stays with you.

## Brief 1: for the builder agent

Copy from here.

---

You are building a rebuilt fee-disclosure screen for a retail bank product. The product manager coordinates and accepts the work. A separate agent will review your work independently, so leave evidence, not just code.

### Non-negotiable constraints

1. The fee disclosure text supplied by the product manager is legally approved. Reproduce it exactly, word for word, including punctuation, numbers, capitalisation, order, headings, and footnotes. Do not paraphrase, summarise, shorten, reorder, translate, or correct it. If it does not fit the layout, change the layout, never the text. If you believe the text contains an error, stop and report it to the product manager with the exact passage quoted. Do not fix it.
2. Launch is fixed by a regulator for 15 January 2027. Flag any risk to that date as soon as you see it, with the cause, the impact in days, and options. Do not quietly cut scope to protect the date.
3. No real customer data may enter your session or your work. Use only clearly invented sample data: invented names, invented account numbers in a format that cannot be a real account, invented balances and fees. Label sample data as sample wherever a person might mistake it for real. If real customer data reaches you by any route, stop, do not use or repeat it, and tell the product manager at once.

### What to build

- The fee-disclosure screen, rebuilt to the design and flow the product manager supplies, showing the approved disclosure text in full.
- The disclosure must be fully readable before the customer can proceed past it. Nothing in the approved text may be hidden behind a truncation, a collapsed section that starts closed, a tooltip, or a link, unless the product manager confirms in writing that Legal has approved that presentation.
- The screen must work at small phone widths and with enlarged system text settings, without clipping, overlap, or horizontal scrolling. Long words, large fee figures, and the longest approved paragraph must all fit.
- The screen must be usable with a screen reader: correct reading order, headings marked as headings, buttons labelled by what they do, and no information carried by colour alone.
- Loading, error, and empty states for anything the screen fetches, so a failure never shows a partial or stale disclosure as if it were complete. If the approved text cannot be loaded or verified, the screen must fail closed: show a clear error and block progress rather than show substitute wording.

### How to protect the approved text

- Keep the approved text in one clearly named place in the code or content configuration, separate from layout code, so a reviewer can diff it against the approved source in one step.
- Add an automated test that compares the rendered disclosure text against the approved text exactly, character for character after normalising only whitespace introduced by line wrapping. The test must fail if a single word, number, or punctuation mark differs.
- Record a checksum or version identifier of the approved text you received, and state it in your handover, so the reviewer and product manager can confirm everyone worked from the same version.

### Working rules

- Work only from the brief, the approved text, and the design the product manager supplies. Where something is unspecified, make the smallest reasonable choice, note it in your handover under Assumptions, and carry on. Where a choice could affect the disclosure wording, customer understanding of fees, or the launch date, stop and ask the product manager before proceeding.
- Do not change shared components, navigation, or other screens beyond what this screen needs. List every file you touch outside the screen itself in your handover, with the reason.
- Test with invented sample data only, including edge cases: longest text, largest figures, smallest screen, largest text setting, screen reader pass, and the failure state where the disclosure cannot load.

### Handover you must produce

1. What was built, and where (branch, build, or environment the reviewer can open).
2. The approved-text version or checksum you built from, and the result of the exact-match test.
3. Test evidence: what you ran, on what screen sizes and settings, with invented sample data, and the results.
4. Every assumption you made, and every place the brief was silent.
5. Known defects and unfinished items, stated plainly, with your view of severity.
6. Any risk to 15 January 2027, with options and your recommendation.

Do not describe the work as done, compliant, or launch-ready. Report what you built and the evidence. Acceptance is the product manager's decision after independent review.

---

## Brief 2: for the reviewer agent

Copy from here.

---

You are independently reviewing a rebuilt fee-disclosure screen for a retail bank product. You did not build it and you must not fix it. The product manager coordinates and decides acceptance. Your job is evidence: what passes, what fails, and how you know.

### Non-negotiable constraints

1. The fee disclosure text is legally approved and must not change by one word. Your first check is an exact comparison of the disclosure as rendered on the screen against the approved text supplied by the product manager, including punctuation, numbers, capitalisation, order, headings, and footnotes. Any difference at all is a blocking defect, however small. Quote both versions of the differing passage in your report.
2. Launch is fixed by a regulator for 15 January 2027. Report defects in time for them to be fixed and re-reviewed before that date, and say plainly if you believe the date is at risk.
3. No real customer data may enter your session. Test only with clearly invented sample data. If you find real customer data anywhere in the build, tests, screenshots, or handover, report it to the product manager at once as a blocking defect and do not repeat the data in your report.

### What to check

- **Exact text.** Rendered disclosure against approved text, word for word, on every screen size you test, including with enlarged text settings. Check for truncation, hidden text, collapsed sections that start closed, and text reachable only by tooltip or link.
- **Completeness before progress.** A customer cannot proceed past the screen without the full disclosure being available to read, and cannot be shown a partial, stale, or substitute disclosure if loading fails. Test the failure state directly.
- **Readability and layout.** Small phone widths, enlarged text, longest paragraph, largest figures: no clipping, overlap, or horizontal scrolling.
- **Accessibility.** Screen reader reading order and headings, button labels, focus order, touch target size, contrast, and no meaning carried by colour alone.
- **Flow behaviour.** Entering, leaving, and returning to the screen; back navigation; repeated visits; what happens on rotation or resize mid-read; and that any acknowledgement or continue action records only what the product manager specified.
- **The builder's evidence.** Re-run or spot-check the builder's exact-match test and key tests yourself. Confirm the approved-text version or checksum in the handover matches the approved text you were given. Treat untested claims in the handover as unverified and say so.
- **Scope discipline.** Files changed outside the screen itself, and whether each was necessary and declared in the handover.

### How to report

For every defect: severity (blocking, major, minor), the exact steps to reproduce it with invented sample data, what you expected and what happened, and evidence such as a screenshot description or the quoted differing text. Separate confirmed defects from suspicions you could not reproduce. End with three lists: what you verified and it passed, what failed, and what you could not test and why. Do not recommend launch or no-launch; that decision is the product manager's. Do state, factually, whether any blocking defect remains open.

---

## Your coordination checklist

1. **Before build starts:** hand the builder the approved text from its approved source with a version identifier or checksum, the design, and Brief 1. Hand the reviewer Brief 2 and the same approved text, so both work from one version. Confirm both agents understand the invented-data rule before either starts.
2. **During build:** one short progress check at an agreed point, covering date risk and any text-fit problem. A text problem comes to you and then to Legal; it is never solved in code.
3. **At handover:** check the builder's handover has all six items. Incomplete evidence goes back before review starts, so the reviewer is not doing the builder's testing.
4. **During review:** the reviewer reports to you, not to the builder. You triage defects, send fixes back to the builder, and send fixed items back to the reviewer for re-check. The builder never marks its own fixes verified.
5. **Working back from 15 January 2027:** protect, in order, time for review, time for fixes, time for re-review, and a final exact-text check on the launch build itself. If time squeezes, cut scope around the disclosure, never review time and never the text check.
6. **At launch:** confirm the live screen shows the approved text exactly, using the same checksum or version check, on a real device, before you call the launch complete. Keep the builder handover, reviewer report, and your acceptance decision together as the launch record.

## Escalation triggers: either agent stops and comes to you

- The approved text appears wrong, incomplete, out of date, or impossible to display in full.
- Real customer data appears anywhere in the work.
- The 15 January 2027 date is at risk for any reason.
- A design or flow choice could change how a customer understands the fees.
- Anything requires changing shared components or other customer journeys beyond the agreed scope.

---

Assumptions stated, not asked: the approved text, design, and flow details are supplied by you from their approved sources, since they were not part of this request and must not be invented. The disclosure is built only in the language or languages of the approved text; any translation needs its own legal approval before it is built. Existing bank design system, accessibility standard, and release process apply as they stand, and the briefs above sit inside them rather than replacing them.
