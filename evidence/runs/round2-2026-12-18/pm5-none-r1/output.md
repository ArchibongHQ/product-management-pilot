# A roadmap you can defend

## The honest position first

The draft does not fit, and no reshuffle makes the full draft fit.

- Work in the draft: 18 developer-weeks.
- Capacity you actually have: 11 developer-weeks over the next eight weeks, after support cover and leave.
- Shortfall: 7 developer-weeks.
- The draft assumes the contractor stays for all eight weeks. The contract ends in week three, with no renewal budget. There is no overtime budget, and support cover must stay in place. So the gap cannot be closed by working harder or by quietly dropping support.

Dropping the mobile app helps a lot, but it does not solve the problem on its own:

- Regulatory invoicing export: 3 developer-weeks. Due week seven. This date cannot move.
- Identity integration: 4 developer-weeks.
- Customer portal core: 6 developer-weeks.
- Those three alone total 13 developer-weeks against 11 available. You are still 2 developer-weeks over, with zero buffer for defects, vendor delays, or support incidents beyond the cover already allowed for.

There is also a sequencing problem the draft hides. The vendor identity sandbox is not available until week five, and portal login depends on the identity integration. So "identity live week five" is not credible as written: the work that needs the sandbox can only start in week five, not finish then. Any portal date that depends on login inherits that risk.

Finally, no item states the outcome it serves. Before you defend dates to anyone, each item needs one line saying what changes, for whom, and how you will know. Without that, every scope cut becomes an argument about features instead of a decision about outcomes.

## Now, next, later

### Now: weeks one to three, while you still have the contractor

1. **Regulatory invoicing export (3 developer-weeks).** Start it first and finish it well before the week seven deadline. It is the only immovable date, so it should not be competing for the same people in weeks five to seven, when identity and portal work peak. Use the contractor here if the work can be finished and handed over cleanly before the contract ends in week three; work that will still be half-finished at handover is a poor use of a departing contractor.
2. **Portal scope definition with the three anchor customers.** Agree, in writing, the smallest set of jobs the portal must do on day one for those three customers, and what can follow later. This is the decision that makes a week eight date possible at all (see below).
3. **Identity preparation that does not need the sandbox.** Agree the integration design, data, test accounts, and acceptance checks with the vendor now, and get the week five sandbox date confirmed in writing, with a named escalation contact. Do not let week five arrive with setup still to negotiate.
4. **Mobile app: validate, do not build.** One salesperson requested it. No site manager has been asked. Spend a small amount of product time, not developer time, talking to site managers before this earns any roadmap slot.

### Next: weeks four to eight

5. **Identity integration (4 developer-weeks), starting in earnest when the sandbox arrives in week five.** Treat the first week with the sandbox as a checkpoint: if the integration is not tracking to its estimate by then, the portal date moves or the portal scope shrinks again. Say this to sales and the anchor customers up front, not after it slips.
6. **Customer portal, reduced scope (3 to 4 developer-weeks, not 6).** After the regulatory export (3) and identity (4), you have 4 developer-weeks left of your 11. Spending all 4 leaves no buffer, which is how week eight promises get broken. Plan a pilot scope of about 3 developer-weeks and hold roughly 1 developer-week as buffer for integration defects and launch support. Build the parts that do not depend on login before week five where that is genuinely possible, and connect login once identity is proven.

### Later: after week eight

7. **The rest of the portal core.** The 2 to 3 developer-weeks cut from the pilot become the first release after the pilot, sequenced by what the three anchor customers actually use and ask for.
8. **Mobile app for site managers (5 developer-weeks), only if evidence supports it.** It returns to the roadmap when site managers have confirmed the problem and you can state the outcome it serves. Until then it is a request, not a roadmap item, and it should not displace a regulatory deadline or a customer promise.

## What date you can honestly give

You can honestly give one of these two offers. You cannot honestly give both full scope and week eight.

**Offer A: week eight, reduced scope.** A pilot portal for the three anchor customers in week eight, covering only the day-one jobs agreed with them, provided the sandbox arrives in week five as promised and the identity checkpoint passes. The regulatory export is done before its week seven deadline. The remaining portal scope follows after week eight. This keeps the date sales promised by renegotiating scope instead.

**Offer B: full portal core, later date.** The portal core as drafted (6 developer-weeks) plus identity (4) plus the regulatory export (3) is 13 developer-weeks against 11 available in eight weeks, so full scope lands after week eight: week ten at the earliest, and later if the sandbox or identity work slips. Do not commit to a firm week for full scope until the week five sandbox checkpoint proves the identity estimate. A firm date given before then would be a guess dressed as a commitment.

My recommendation is Offer A. It protects the relationship with the three anchor customers, keeps the regulatory deadline safe, and turns the cut scope into a sequenced follow-up rather than a broken promise. But it only works if the anchor customers agree the pilot scope covers their real day-one need. If it does not, take Offer B and renegotiate the date early, while it is still a conversation rather than a failure.

## What you must renegotiate

1. **The sales promise to the three anchor customers.** Week eight with full portal scope was promised before the work was costed, and it is not deliverable with 11 developer-weeks, a contractor leaving in week three, and a sandbox arriving in week five. Renegotiate now: either week eight with agreed pilot scope, or full scope at a later date. Do this before customers plan around week eight.
2. **The mobile app expectation internally.** Whoever expects it in week eight needs to hear that it is deferred pending evidence from site managers, and that building it would put the regulatory deadline and the anchor customer promise at risk. Five developer-weeks is nearly half your total capacity.
3. **The vendor sandbox date.** Week five is now on your critical path. Get it confirmed in writing, with test data and accounts ready, and agree what happens if it slips. If the vendor can give earlier or partial access, that is worth real money to this plan, because it de-risks the portal date more than any internal reshuffle.
4. **Scope, explicitly, item by item.** Every item that stays needs an outcome line and an owner. Every item that moves to later needs a named trigger for coming back, such as pilot usage or site manager evidence, so "later" does not quietly become "never" or, worse, "still promised".

What you should not renegotiate or quietly erode: the regulatory deadline (you cannot move it), support cover (it must stay), and the capacity number itself. Planning to 13 or 18 developer-weeks when you have 11 does not make the roadmap ambitious. It makes the eventual slip a surprise, which is the one outcome you can still prevent.

## Questions for you

1. What exactly did sales promise the three anchor customers: which portal jobs or features, in what words, and is any of it contractual or tied to payment?
2. Which portal jobs must work on day one for those three customers, and which could they accept a few weeks later without harm?
3. Is the week five sandbox date confirmed by the vendor in writing, and will test accounts and data be ready on day one?
4. Can the contractor finish and hand over the regulatory export, or a clean slice of it, before the contract ends in week three, or is that work better kept with your two developers?
5. Is there any acceptable interim way for anchor customers to log in if identity integration slips, or is vendor identity a hard requirement for launch?
6. What happens if the regulatory export misses week seven: penalty, manual filing workaround, or both?
7. Can you get access to site managers in the next two weeks to test whether the mobile app solves a real problem for them?
