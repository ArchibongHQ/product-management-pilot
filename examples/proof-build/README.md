# Proof build: clinic appointment waitlist

This is our own example, built by following the Pilot flow on a small
generic product. It is a local example, not a live product. It has no
users, no payments, no accounts and no server. Nothing here is a result
or a testimonial. The clinic, the people and the prices are sample data:
a dental clinic in Toronto, prices in Canadian dollars.

Open `index.html` in a browser. It runs offline in one file. Run the
check on its core logic with:

```text
node examples/proof-build/test_waitlist.cjs
```

The test reads the logic out of `index.html` itself, so it proves the
code the page ships, not a copy kept beside it.

## Proposal summary

Problem, as a hypothesis to test, not as a proven fact: when a patient
cancels at short notice, front-desk staff phone around to fill the slot,
and the slot often stays empty. The smallest useful product is a waitlist
that knows who wants which service, how urgent it is, and how long each
person has waited, then offers a freed slot in that order.

Claims marked by kind, the way the propose skill requires:

- Observed fact: none yet. No clinic has been interviewed for this
  example, and no numbers are claimed.
- Inference: a fair, visible order beats phoning from memory, because
  staff can defend the order to a patient who asks.
- Unsupported assumption, and the weakest one: clinics will keep the
  waitlist current. If staff stop adding names, the list goes stale and
  every offer misses. A real proposal would test this first, with one
  clinic and one week of real cancellations, before any build.

Scope for this example build: join the waitlist, refuse duplicates for
the same service, rank by urgency plus days waited, offer a freed slot
to the top match, and record accept or decline. Out of scope: accounts,
reminders by text or email, payments, calendar sync, and storing data
between visits. Each of those is a later phase with its own decision.

## Decision record

- Decision: one self-contained HTML file, no build step, no server.
  Reason: the example must open anywhere and prove the flow, not a
  stack. A real clinic product would need accounts, storage and
  privacy work before touching patient data, and the app-stack pack
  covers that path.
- Decision: urgency points are routine 0, soon 10, urgent 25, plus one
  point per day waited. Reason: urgent need wins early, but nobody
  waits forever behind newer urgent entries. The numbers are a starting
  point the owner can change, not a finding.
- Decision: a decline returns the patient to waiting with their
  original join date. Reason: one missed offer should not punish
  someone who was at work when the slot freed up.
- Decision: sample data is labelled on the page itself. Reason: a
  reader must never mistake example names for real users.
- Decider: the owner, for this example. A real build records the named
  owner and the date here.

## Release gate record

Gate question: may this go to real clinics and real patients?

Answer: no. This is a local example, and the gate record says why, with
evidence for each line:

| Precondition | Evidence | State |
| --- | --- | --- |
| Core logic tested | `node examples/proof-build/test_waitlist.cjs` passes | Met for the example |
| Works offline, one file | Open `index.html` with no network | Met for the example |
| Real user evidence | No clinic interviewed, no waitlist kept by staff | Not met |
| Patient data handling | Nothing is stored, so nothing is protected yet | Not met for real use |
| Accounts and access control | None exist | Not met for real use |
| Legal pages from the code | No data collected, so no pages drafted | Not met for real use |
| Payments | None taken, by design | Not applicable |
| Owner sign-off to release | Withheld. Example only | No-go |

What a different user would do differently: a clinic group with three
sites would need one list per site and staff accounts. A physiotherapy
practice would rank by treatment plan stage, not urgency alone. A
product in another country would change currency, language and reminder
rules, and check local health-data duties before storing any contact
detail. The flow stays the same. The decisions change, and the records
above are where those decisions get written down.

## Live or local: decided local, 18 December 2026

This example stays local and labelled. Publishing it live was
checked: every public hosting route needs a hosting account, a
domain, or spend, and a private workspace page is not a public
route a repo reader can use. None of that is worth it for an
example with no users and a no-go gate answer. The one file runs
offline in any browser, which is the proof it exists to give:
the flow was followed, the logic is tested, the gate said no-go
for real use. If a real clinic ever pilots it, that pilot gets
its own hosting decision, accounts, data duties and gate.
