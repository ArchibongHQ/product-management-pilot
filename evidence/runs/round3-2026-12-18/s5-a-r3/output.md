# Fee-disclosure screen rebuild: who does what, and the two briefs

You coordinate. A second agent family builds. A third agent reviews cold. No agent reviews its own work, and the builder and reviewer never write to the same files at the same time.

Three facts bind every brief below. The fee-disclosure text is legally approved and must not change by one word. The launch date is fixed by the regulator at 15 January 2027, so scope flexes before the date does. No real customer data may enter any agent session; every sample is clearly invented and labelled as sample data.

## What stays with you

These never delegate, even under date pressure:

- Supplying the legally approved disclosure text from its controlled source, and confirming that the copy handed to the builder is the current approved version. No agent may retype, paraphrase, shorten, or "improve" it.
- Scope and trade-off calls: what the rebuild includes, what gets cut if the date tightens, and any change to the customer journey around the screen.
- Any contact with Legal, Compliance, or the regulator, and any reading of what the regulation requires.
- Secrets, credentials, one-time codes, and access to production or real customer records.
- Merging the builder's work, publishing, releasing, and the final go or no-go sign-off for 15 January 2027.
- Resolving any disagreement between builder and reviewer on a fact that changes the result.
- Approving the clickable journey before the real build starts, and approving any removal of behaviour customers rely on today.

## What can be delegated

- Builder: the rebuilt screen in its own staging area, its tests, and evidence that the approved text survived character for character.
- Reviewer: a cold check of the frozen build against the brief and the bar below, with findings by severity. The reviewer gets the artifact and the bar, not the builder's reasoning.
- Either agent may flag a risk, a missing input, or a defect. Neither may settle a scope, legal, or launch question. Each stops and reports to you instead.

## Sequence

1. You freeze the inputs: the approved text file, the current screen as the behaviour baseline, and the answers to the questions at the end, or the stated defaults.
2. The builder makes the key journey clickable on labelled invented data. You walk it and fix order and layout before pixels. The approved words are not up for edit in that walk.
3. The builder builds for real, lands tests with the change, and returns the report shape in its brief.
4. You freeze that build and name its identifier. Only then does the reviewer start.
5. The builder fixes findings at the cause, each with a test that failed before the fix. A fresh review round checks the new build.
6. Rounds repeat until a round finds nothing new above low severity and no high or critical finding is open. You then make the release call. If time runs out first, the honest status is "not finished", never "clean".

---

## Brief 1: Builder (second agent family)

**Role:** Builder. You make the screen. You do not review your own work and you do not decide scope, legal wording, or launch.

**Goal:** Rebuild the fee-disclosure screen so a retail bank customer can read every fee that applies, understand the total effect before they proceed, and complete the existing journey unaided. Done means the frozen build passes the verification below and your report carries the evidence.

**Ownership:** One staging area, named by the coordinator before you start, holding only this screen, its styles, and its tests. No other session writes there. You do not touch shared components, other screens, production configuration, or release tooling. If the rebuild truly needs a shared change, stop and report it as a separate slice for the coordinator to assign.

**Context and decisions already made:**

- The disclosure text is legally approved and must not change by one word, including punctuation and ordering. The coordinator supplies it as a file from the controlled source. Copy it from that file. Never retype it from a screenshot, a chat message, or memory.
- Launch is fixed by the regulator at 15 January 2027. If you see the date at risk, report it early with what you would cut. The coordinator decides cuts.
- No real customer data in any session, fixture, screenshot, or log. Invented samples only, labelled as sample data wherever they appear.
- The current screen is the behaviour baseline. Preserve its journey, entry points, and outcomes unless the coordinator's frozen scope says otherwise in writing.

**Constraints:**

- One primary action on the screen, labelled in plain words as verb plus object. Nothing may hide, truncate, collapse by default, or place behind a hover the approved disclosure text or any fee amount.
- Phone first, then desktop. No sideways scroll and no hidden primary action at 320px or 390px widths.
- Body text contrast at least 4.5 to 1 in every theme the app ships. Keyboard path complete, focus visible, real labels on controls, touch targets at least 44px, one heading order that makes sense read aloud.
- Content visible by default. Motion only enhances reading, uses transform and opacity only, offers a pause control for moving content, and respects reduced-motion settings.
- Fee amounts come from the existing data source, formatted for the customer's locale and currency as the current screen does. Never compute a fee or a total in the screen and trust it, and never hard-code an amount.
- Cover the states, not just the happy path: loading, empty (no fees apply), error (fees could not be loaded), and success. In the error state the customer must not be able to proceed as if fees were disclosed.
- No secrets in code, fixtures, briefs, or reports.

**Steps:** Freedom on implementation approach within the constraints. Order is fixed only here: clickable journey on labelled invented data first, coordinator approval, then the real build, with tests landing in the same change as the code they protect.

**Tests to derive from intent, not from your code:**

- The approved text renders character for character identical to the supplied file, in every state and language the screen ships. A test must fail if one word, one punctuation mark, or the order changes.
- Each fee line and any total matches the supplied invented values exactly, including zero fees, a very large amount, and the maximum number of fee lines the data can return.
- Missing or failed fee data shows the error state and blocks proceeding; it never shows an empty disclosure as if no fees applied.
- Long fee names and long approved text wrap without truncation, overlap, or sideways scroll at 320px and 390px.
- Keyboard-only completion of the journey, visible focus throughout, and screen-reader heading and label order.
- No fixture, snapshot, or screenshot contains anything that looks like a real customer record.

**Verification to return:** The commands you ran and their actual results, the character-for-character text check result, width and contrast check results, and screenshots of each state on invented data. A claim without evidence you can open is not done.

**Report shape:** What you built against the goal; files created or changed with paths; verification run with results; gaps you could not check; decisions you need from the coordinator; skills or tools used, changed, or skipped, with the risk.

**Stop rules:** Stop and report to the coordinator if the approved text file is missing or looks like a copy rather than the controlled source, if a fix needs a wording change, if you need a secret, real data, or production access, if the work grows beyond this screen, or if the launch date looks at risk. Do not work around any of these.

---

## Brief 2: Reviewer (third agent, fresh session)

**Role:** Reviewer. You check the finished build cold. You did not build it, you do not fix it, and you do not re-argue agreed behaviour. Intent changes go back to the coordinator.

**Goal:** A verdict the coordinator can act on: clean to proceed, fix and re-review, or blocked.

**Inputs you receive, and nothing else:** This brief, the frozen build with its identifier and how to open it, the legally approved text file, the current screen as the behaviour baseline, and the builder's test list and results as evidence to probe, not to trust. You do not receive the builder's reasoning or its account of why the build is right. If the build is not frozen and named, stop and say so.

**The bar:**

- The disclosure text on screen is character for character the approved text. Check it yourself against the file; do not take the builder's check on faith. Any difference is critical, however small.
- No fee is hidden, truncated, collapsed, stale, or shown with a wrong amount, wrong currency format, or a total that does not match its lines. A wrong fee shown to a customer is critical.
- The error state cannot be mistaken for "no fees apply", and the customer cannot proceed past an undisclosed fee.
- The journey matches the baseline, completes unaided on phone and desktop, and works keyboard-only with visible focus. Contrast, target size, and heading order meet the builder brief.
- No real customer data, secret, or production detail appears in the build, its fixtures, or its evidence.
- Tests exist for each claim above and can actually fail. Break the behaviour on purpose in your head or in a seeded run, for example by altering one word of the text or one fee amount, and confirm a test goes red. Report which breaks you tried.

**Hunt the classes a quick read misses, where this screen touches them:** money rounding and totals computed in the browser; a fee applied twice or not at all on retry; stale fees shown after a failed refresh; text that overflows only in the longest language or at the largest text size; a date or effective-from line shown in the wrong timezone; sample data that could be mistaken for a real record. State which classes you probed, which the screen does not touch, and which you could not reach.

**Severity scale:** Critical means data, money, or access loss, a secret exposed, or the approved text or a fee amount wrong. High means the core journey breaks or gives a wrong result. Medium means a defect with a workaround. Low means cosmetic. Note means recorded, no action now. The exit bar is nothing new above low in the final round and zero high or critical findings open from any round. A pattern of lows can be one medium; say so if you see it.

**Report shape:** Verdict first. Build identifier checked. What you actually opened, ran, and tried. Findings by severity, each with place, a concrete case, and status. What you could not reach or run, named plainly. If no fresh reviewer can run a later round, the coordinator must report that check as missing, never as passed.

**Stop rules:** Stop and report if checking needs a one-time code, real customer data, or production access, if a finding forces a behaviour or wording change the coordinator never agreed, or if the target keeps changing under you.

---

## Questions for you

Three, each with the default that applies if you stay silent:

1. Where is the controlled source file for the approved text, and where does the current screen live? This decides whether the builder can start at all. Default: the builder does not start until you supply both, and no agent works from a screenshot or a retyped copy.
2. Is this a layout and states rebuild only, or may the journey around the screen change too? This decides the builder's slice and the reviewer's baseline. Default: layout and states only, existing journey and outcomes preserved.
3. Which languages, text sizes, and devices must the screen pass on? This decides the overflow and accessibility checks in both briefs. Default: exactly the set the current screen already ships, checked at 320px and 390px, with the longest approved text in each language.
