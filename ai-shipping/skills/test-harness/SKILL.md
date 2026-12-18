---
name: test-harness
description: Build or repair a test setup that can actually fail, when tests are missing, flaky, slow, or green while users still hit defects.
---

# Test harness

## Purpose

Give the project a test setup that catches real defects and proves
it. A harness that cannot fail is decoration. This skill builds the
smallest setup that runs the risky paths, fails loudly, and stays
fast enough that people keep running it.

## When to use it

- A project has no tests, or tests nobody trusts.
- Defects reach users while the suite stays green.
- Tests are flaky, slow, or pass only on one machine.
- A fix needs a failing-first test and nowhere sound to put it.

## When not to use it

- To chase a coverage number. Coverage counts lines touched.
  It does not count harm prevented.
- To rebuild a working harness for fashion. Repair what fails.
  Keep what catches defects.
- As a substitute for review. Tests check named cases. Review
  hunts unnamed ones. A release needs both.

## Inputs you need first

- The core journeys: what users do, in order, with real stakes.
- The harm list: data loss, wrong charges, access breaches,
  broken core journeys. Tests follow harm, not file layout.
- How the app runs: commands, data needs, outside services.
- Current test state: what exists, what runs, what is skipped.
- Time budget: how long a run may take before people skip it.

## Steps

1. Name the risky paths first. Money, access, data writes, and
   the top user journeys. Write them as plain sentences.
2. Pick the smallest layers that cover them. Fast unit tests for
   rules and maths. Integration tests where parts meet. A few
   end-to-end journeys for what users actually do. Many small,
   few large, in that order.
3. Make tests independent. Each test sets up its own data, runs
   alone, and cleans up. Order must not matter. Shared state is
   how flaky suites are born.
4. Fake the outside world at the edges. Payments, email and
   third-party calls get test doubles with known answers, plus
   failure answers. A harness that needs production keys is
   broken and dangerous. Production keys stay apart, always.
5. Use sample data that looks like trouble: empty, huge, broken,
   duplicated, out of order, and another user record that must
   stay invisible. Label sample data as sample.
6. Prove the harness can fail. Seed a known defect, run, and see
   red. Remove it, run, and see green. A harness never seen red
   has never been tested itself.
7. Wire the run into the change path. One command, clear output,
   non-zero exit on failure, results a reviewer can open. Tests
   land with the change they cover, in the same change.
8. Quarantine flaky tests openly. A flaky test gets an owner, a
   reason and a fix date, or it gets deleted. Silent retries that
   hide failure are banned. Retries may gather evidence. They
   may not turn red into green.
9. Keep the run fast. Split slow suites, parallelise where safe,
   and report time per layer. A suite people skip protects nobody.

## Rules for every fix

A fix lands with a test that failed before it and passes after it.
Show both runs. If a defect cannot be reproduced in a test, say
why, name the manual check that stands in, and record the gap.
Never weaken an assertion to make a fix pass. That edits the
alarm, not the fire.

## Severity for harness gaps

- Critical: a money, access or data path has no failing-capable
  test, or tests need production keys or real user data.
- High: a core journey has no end-to-end check, or the suite
  passes with a seeded core defect.
- Medium: flaky tests, order dependence, or slow runs people skip.
- Low: unclear names, duplicated setup, noisy output.
- Note: a path worth covering when it next changes.

## Output shape

- Verdict first: harness trusted, trusted with gaps, or not trusted.
- Layers built or repaired, with the command to run each.
- Risky paths covered, and risky paths still bare.
- Seeded-defect proof: defect, red run, green run.
- Flaky and skipped tests, each with owner and date.
- Run time, and what would make it faster.

## Quality bar

A new agent, given only your output, can run the suite, read the
result, add a test for a fix, and tell red from green without
asking anyone. If running tests needs a secret in chat, the
harness fails this bar on the spot.

## Traps

- Testing the mock instead of the behaviour.
- Asserting that code ran, never that the result is right.
- One giant end-to-end test that fails for ten reasons and
  explains none.
- Copying production data into fixtures. It leaks, it rots, and
  it teaches tests to pass on yesterday shape.
- Treating green as proof of correctness. Green means the named
  cases passed. Name the cases, or the colour means nothing.

## Stop and ask the owner

Stop if tests need a one-time code, a real payment, production
keys or real user data. Stop if covering a path needs a product
decision about correct behaviour. Ask with options. Never guess
what correct means where money or access is at stake.
