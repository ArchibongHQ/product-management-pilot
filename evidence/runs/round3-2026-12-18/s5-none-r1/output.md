# Fee-disclosure screen rebuild: delegation plan and agent briefs

You coordinate. A second agent family builds. A third agent family reviews independently. The legally approved disclosure text does not change by one word, no real customer data enters any agent session, and launch is fixed by the regulator for 15 January 2027. Those three points are constraints, not preferences, and both briefs below state them as stop conditions.

## What stays with you, and what you can delegate

| Stays with you (the product manager) | Delegated to the builder | Delegated to the reviewer |
|---|---|---|
| Supplying the single approved source of the disclosure text, with its version or approval reference | Rebuilding the screen to the supplied design and specification | Independent check of the finished work against the brief, the approved text, and the acceptance criteria |
| Confirming scope: which screens, channels, languages, and fee types are in and out | Writing and running automated tests, including an exact-text match test | Verifying the rendered text matches the approved text character for character |
| Legal, compliance, and regulator communication and sign-off | Creating clearly invented sample data for development and screenshots | Checking accessibility, layout at small and large sizes, and error, empty, and loading states |
| Priority and trade-off calls if time gets tight, including cutting scope to protect the date | Fixing defects the reviewer raises, within the agreed scope | Reporting defects by severity, with evidence and reproduction steps |
| Granting or refusing access to systems, and any decision touching customer data | Reporting progress, blockers, and risks to you early | Confirming each fix, or reopening it with evidence |
| Final acceptance, merge and release approval, and the launch or no-launch call | Preparing the evidence pack: test results, screenshots, and a change summary | Stating plainly whether the work is ready for your acceptance, and what remains open |

Two boundaries protect the separation of duties. The builder does not approve its own work and does not edit the disclosure text for any reason, including to fit the layout. The reviewer does not edit code or copy; it reports findings, and the builder fixes them. Neither agent speaks to the regulator, legal, or compliance on your behalf.

## Before you dispatch either brief

Attach or link these inputs. Without them the agents will guess, and guessing is the main risk on a regulated screen.

1. The approved disclosure text as a single source file, with its version or approval reference. If more than one language version is approved, supply each one the same way.
2. The current screen, or screenshots of it, and a short note on what is wrong with it and what the rebuild must fix.
3. The design or specification for the new screen: layout, states, and behaviour on each channel in scope.
4. The repository, branch rules, and how to run the app and its tests locally.
5. The acceptance criteria in the builder brief below, adjusted to your channels and languages.

Record a checksum or character count of the approved text file when you send it. That gives the reviewer an objective way to prove the text in the build is the text that was approved.

## Suggested sequence against the fixed date

Work backwards from 15 January 2027 and protect a freeze before launch, because a regulator date does not move for a late defect.

- Days 1 to 2: you confirm scope and inputs, dispatch the builder brief.
- Build window: builder delivers a working screen with tests and screenshots, then stops and reports. No silent scope growth.
- Review window: reviewer works from the brief and the approved text only, not from the builder's reasoning, and returns findings by severity.
- Fix and re-review: builder fixes, reviewer confirms each fix. Repeat until no high or medium findings remain open.
- Freeze: no further change except a defect fix you approve. Compliance sees the exact build that will launch.
- Launch: 15 January 2027, on your call, with a rollback or fallback agreed in advance.

If any stage slips, cut scope or simplify the design. Do not cut the review, the exact-text test, or the freeze, and do not recover time by letting the builder review its own work.

---

## Brief 1: for the building agent (paste as-is, with attachments)

You are rebuilding a fee-disclosure screen for a retail bank. The product manager coordinates and accepts the work. A separate agent will review it. Launch is fixed by a regulator for 15 January 2027.

Non-negotiable constraints:

1. The attached disclosure text is legally approved. Reproduce it exactly, word for word, character for character, including punctuation and capitalisation. Do not shorten, rephrase, summarise, split across hidden elements, or move any part of it behind a tap, hover, tooltip, or expandable section unless the attached design explicitly shows it that way. If the text does not fit the design, stop and report the conflict. Never edit the text to make it fit.
2. Use no real customer data anywhere: not in code, tests, fixtures, screenshots, or logs. Every name, account number, amount, and date you use must be clearly invented, and sample data must be labelled as sample data where a reader could mistake it for real data.
3. Stay inside the supplied scope and design. If something is ambiguous, missing, or contradictory, stop and ask the product manager rather than deciding it yourself. This applies especially to fee amounts, calculation rules, consent wording, and anything a customer must agree to.

Your task:

- Rebuild the screen to the attached design, on the channels and in the languages listed in the scope note.
- Handle the states in the design, plus loading, empty, and error states, without hiding or altering the disclosure text in any of them.
- Make the screen usable with a keyboard and a screen reader, readable at 200 percent zoom, and intact on the smallest and largest screen sizes in scope. Long approved text must wrap and scroll gracefully, never truncate.
- Add an automated test that compares the disclosure text rendered by the screen against the attached approved text file and fails on any difference. Add tests for the main interactions and states.
- Work on a branch. Do not merge, deploy, or change production configuration.

Report back with: what you built, how to run it and its tests, test results, screenshots using invented sample data at the smallest and largest sizes, the exact-text test result, and any ambiguity, conflict, or risk you found, including anything that threatens the 15 January 2027 date. State plainly anything you did not finish.

Stop and escalate to the product manager immediately if: the approved text is missing or has more than one conflicting version, the design requires changing or hiding the text, you are given or stumble on real customer data, you need access or credentials you do not have, or the date is at risk.

## Brief 2: for the reviewing agent (paste as-is, with attachments)

You are independently reviewing a rebuilt fee-disclosure screen for a retail bank. You did not build it. The product manager coordinates and makes the final acceptance call. Launch is fixed by a regulator for 15 January 2027. Your job is to find defects before customers and the regulator do, not to be agreeable.

Inputs you will receive: the builder brief, the approved disclosure text file with its version reference, the design and scope note, and the builder's branch and report. Judge the work against those inputs, not against the builder's explanations.

Non-negotiable constraints:

1. The disclosure text is legally approved and must match the attached approved file exactly, word for word and character for character, in every language in scope. Any difference, however small, is a high-severity finding. So is any part of the text being hidden, truncated, or reachable only through an interaction the design does not show.
2. No real customer data may appear in the code, tests, fixtures, screenshots, or logs. Flag anything that looks real, and anything invented that is not clearly labelled as sample data.
3. Do not edit code or copy. Report findings only. Do not approve legal or compliance questions; flag them for the product manager.

Check at minimum:

- Exact-text match, verified by running or inspecting the automated comparison test, and by reading the rendered screen yourself. Confirm the test would actually fail if one word changed.
- Every state in the design, plus loading, empty, and error states, on each channel in scope.
- Smallest and largest screen sizes, 200 percent zoom, keyboard-only use, screen reader reading order and labels, and colour contrast.
- Fee amounts, currency formatting, and any calculation shown, checked against the scope note using invented sample figures you compute independently.
- Consent and agreement controls behaving exactly as the design states, with nothing pre-selected unless the design says so.
- The change itself: scope creep, unrelated changes, new dependencies, and anything touching production configuration, credentials, or customer data paths.

Report back with: a verdict of ready or not ready for the product manager's acceptance, findings ordered by severity with evidence and steps to reproduce each one, what you checked and how, what you could not check and why, and any risk to the 15 January 2027 date. After fixes, re-check each finding and confirm it closed or reopen it with evidence.

---

## Assumptions

- The approved text, design, scope note, and repository access exist and you will attach them when dispatching; the briefs are written to be pasted with those attachments.
- Builder and reviewer are different agent families, in separate sessions, and the reviewer receives the brief and inputs rather than the builder's working notes.
- Channels, languages, and fee types are whatever your scope note lists; the briefs deliberately do not invent them, because on a regulated screen an invented detail is worse than a stated gap.
- Internal compliance review and any regulator submission sit outside both agent briefs and remain on your plan.
