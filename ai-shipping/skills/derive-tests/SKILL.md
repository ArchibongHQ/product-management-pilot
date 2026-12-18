---
name: derive-tests
description: Derive tests from intent, defects and risk, when a feature needs coverage, a bug needs a failing test, or existing tests miss the risky paths.
---

# Derive tests

## Purpose

Turn intent into cases that can fail. A good test names a user, an
action, and a result that must hold. This skill derives those cases
from the brief, from defects, and from harm, then lands them with
the change they protect.

## When to use it

- A feature is briefed and tests should exist before or with it.
- A defect is reported and needs a failing test before any fix.
- Review finds a risky path with no coverage.
- Existing tests pass while users still hit the same class of bug.

## When not to use it

- To mirror the code line by line. Tests derived from code prove
  code does what code does. Derive from intent and harm instead.
- To inflate counts. Ten sharp cases beat a hundred soft ones.
- Where correct behaviour is undecided. Get the owner call first.
  A test that guesses intent locks the guess in.

## Sources to derive from

- Intent claims: who can do what, and what must never happen.
- Defect reports: each one becomes a case that fails today.
- Boundaries: empty, one, many, maximum, just past maximum.
- Permissions: owner, other user, signed out, admin, expired role.
- Money and numbers: rounding, zero, negative, huge, repeated.
- Time: timezone edges, expiry, ordering, clocks going backwards.
- Failure: outside service down, partial write, retry, duplicate.
- State: first run, returning user, deleted record, stale data.

## Steps

1. List intent claims as single sentences. One claim, one or
   more cases. A claim with no case is unproven by design.
2. For each claim, write the happy case and the refusal case.
   What must work, and what must be stopped, with what message.
3. Add boundary cases around every number, date and limit in
   the claim. Defects live at edges, not in middles.
4. Add the second-user case wherever data belongs to someone.
   User B must not read, change or guess user A records.
5. Add failure cases for each outside dependency. Down, slow,
   wrong answer, and answer twice. State what the user sees.
6. For a defect, reproduce first. Write the case, watch it fail
   on the broken build, then fix, then watch it pass. Keep both
   run results as evidence. This order is not optional.
7. Name each test for the behaviour, not the function. A failing
   name should tell a stranger what broke for whom.
8. Assert results, not activity. Check the stored record, the
   amount, the message, the access refusal. Code ran is not a
   result.
9. Keep cases independent and data labelled sample. No real user
   data, no production keys, no secret in a fixture, ever.
10. Land tests with the change, in the same change. A test that
    arrives next week guards nothing this week.

## Choosing depth

Spend depth where harm lives. Money maths, access rules and data
writes get unit, integration and journey cases. A label gets a
glance in review. State the depth call in the output so the owner
can argue with it before it matters.

## Severity for missing coverage

- Critical: a never claim has no case, or a money or access path
  can break with every test green.
- High: a core journey lacks its refusal or failure case.
- Medium: boundaries untested around a limit users can reach.
- Low: cosmetic paths untested, checked by eye instead.
- Note: a case worth adding when that area next changes.

## Output shape

- Cases derived, grouped by claim, each with source: intent,
  defect, boundary, permission, failure or state.
- For defect cases: failing run before fix, passing run after.
- Claims still without cases, with severity and reason.
- Depth calls made, and what would change them.
- Command to run the new cases, and the result of running it.

## Quality bar

Break the behaviour on purpose, in your head or in a seeded run,
and at least one case must go red. If you can break it while all
cases stay green, the derivation missed the point. Say which
breaks you tried. Honest gaps beat false coverage.

## Traps

- Copying expected values from the code under test. That makes
  the test agree with the bug.
- Testing only inputs the builder already handled.
- One case asserting ten things, failing with no clue which.
- Fixtures so tidy they hide empty, broken and duplicated data.
- Deleting a failing case to green the suite. A red case is
  information. Fix the code, or get an owner call on intent.

## Stop and ask the owner

Stop where correct behaviour is a product call: prices, refunds,
access, retention, messages to users. Stop if a case needs a
one-time code, a real payment or production data. Present the
options with a recommendation. Then derive from the decision.
