---
name: code-review
description: Review a code change for defects, security risk and missing tests when a change is ready, a pull request opens, or the owner asks for a review.
---

# Code review

## Purpose

Read a change the way a careful stranger would. Find defects before
users do. Say what is wrong, where, how bad it is, and what a fix
looks like. Praise is optional. Precision is not.

## When to use it

- A change is built and ready to merge or release.
- A pull request opens and needs a first honest read.
- A fix lands and someone must check it fixed the cause.

## When not to use it

- As the only check before release. Release also needs fresh
  independent rounds and an owner-signed gate.
- To review your own change and call it independent. You may
  self-check. Label it a self-check, never a review.
- For style taste with no defect behind it. Note it once, as low,
  or leave it out.

## Inputs you need first

- The intent: what this change should do, for whom, and what it
  must never do.
- The diff, plus the code around it. A diff alone hides callers.
- The tests that came with the change, and a run result.
- The docs that came with the change, or a note that none did.
- Any known risk area the owner named: money, access, data loss.

If intent is missing, review for internal defects only, and say the
intent check could not run. Do not invent the intent from the code.
Code shows what was built. It does not show what was wanted.

## Steps

1. Restate the intent in two or three plain sentences. If you
   cannot, that is the first finding.
2. Read the diff once for shape: what files, what surfaces, what
   new trust boundaries. A trust boundary is any place outside
   input crosses into your system.
3. Read it again for defects. Follow each changed path to its
   callers and its error paths. Happy paths are where code looks
   best and breaks least.
4. Check the edges: empty input, huge input, repeated calls,
   partial failure, time and timezone, money rounding, and the
   second user who should not see the first user data.
5. Check access control on the server, for every object touched.
   A hidden button is not access control.
6. Check secrets: none in code, config, logs or error messages.
   Production keys apart from development. A found secret is
   critical, and the fix is rotation, not deletion alone.
7. Check the tests. Do they fail without the change? A test that
   passes on the old code proves nothing about the fix. Is the
   risky path covered, or only the easy one?
8. Check the docs. Do they describe the new behaviour, in words a
   new reader can follow? Stale docs are a finding.
9. Check what the change deletes or migrates. Data loss paths get
   read twice. Irreversible steps get named for the owner.
10. Write findings. One finding per defect. No bundles.

## Severity scale

- Critical: data loss, money loss, access breach, secret exposed.
- High: a core journey breaks or returns a wrong result.
- Medium: a defect with a workaround, or a guard missing where
  harm needs a second fault.
- Low: cosmetic, unclear, or slow in a way users can tolerate.
- Note: worth recording, no action needed now.

Severity follows user harm, not fix effort. A one-line fix can be
critical. A week of work can be low.

## Output shape

- Verdict first: merge, fix first, or needs owner decision.
- Findings, worst first. Each one: severity, place, what happens,
  who it hurts, and the smallest sound fix.
- Tests and docs verdict: landed with the change, or missing.
- What you did not check, and why.
- Questions only the owner can answer, kept separate from defects.

## Quality bar

Every finding names a concrete case: this input, this user, this
result. If you cannot build the case, mark the finding as a
suspicion and say what would confirm it. Never report a defect you
only feel. Never hide one you can show.

## Defect classes to hunt

Beyond the change itself, probe the classes that hide: silent
data loss on partial failure, auth boundaries checked only in
the page, money in floating point or trusted from the browser,
naive local time, migrations the previous release cannot read,
secrets in code or logs, unsigned webhooks, retries with no
idempotency key, deletion that orphans records, backups never
restored. Where the tools are installed, run
tools/check_defect_classes.py first and confirm or dismiss each
hit with evidence. Name the classes probed and the ones the
surface does not touch.

## Traps

- Reviewing the description instead of the code.
- Assuming a caller validates what this code does not.
- Letting a large diff lower the bar. Split the review by surface.
- Repeating a finding the builder already fixed, from stale code.
  Check the exact build in front of you.
- Softening severity so the change can merge today.

## Stop and ask the owner

Stop if the change needs a one-time code, a payment, or an
irreversible step to verify. Stop if fixing a finding means
changing agreed behaviour. Present options with a recommendation.
The owner decides behaviour. You decide nothing by silence.
