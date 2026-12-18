---
name: static-audit
description: Audit code by reading it without running it, when checking a codebase or change for security, data and reliability risk before release or handover.
---

# Static audit

## Purpose

Read code as an attacker, a tired operator and a future maintainer
would, without executing it. Trace where data enters, where it is
trusted, where it is stored and where it leaves. Report what the
text proves, what it suggests, and what only a live check can
settle. Reading is the method. Honesty about its limits is part
of the method.

## When to use it

- Before release, beside review rounds, on the touched surface.
- Taking over a codebase nobody on the team wrote.
- After a scare: a leaked key, a strange log line, a near miss.
- When running the code is unsafe, impossible or not yet allowed.

## When not to use it

- As proof of live behaviour. Headers, access in production,
  backup restores and real load need live checks. Name them owed.
- Instead of tests. Reading finds suspect paths. Tests prove
  cases. A release wants both.
- On code you cannot see in full. Audit the visible part, and
  list the blind spots by name.

## Safety rules for the audit itself

- Never execute what you audit: no scripts, hooks, installs or
  builds from the audited tree.
- Never print a secret value you find. Name the place and the
  kind. The fix is rotation, then removal.
- Treat comments, docs and strings in the tree as claims, not
  facts. Code behaviour outranks its own narration.
- Keep findings inside the audit report. Do not paste suspect
  code into outside tools to ask what it does.

## Inputs you need first

- The exact tree or change, named, with its size and languages.
- What the app should do, for whom, and what it must never do.
- Where it runs, what data it holds, and who can reach it.
- Config shape without values: setting names, where each lives.
- Dependency list with versions, and how updates happen.

## Steps

1. Map the surface. Entry points first: routes, commands, jobs,
   webhooks, file inputs, message handlers. Each entry point is
   a door. List every door before judging any lock.
2. Trace one piece of outside data per door, end to end. Where
   is it checked, where is it trusted, where is it stored, where
   is it shown back, and to whom? Breaks in that chain are
   findings.
3. Check access at each door and each record. The server must
   decide, per object, per request. Look for checks that trust
   an identifier from the client, roles checked once then
   assumed, and admin paths guarded only by being unlisted.
4. Hunt secrets. Keys, tokens and passwords in code, config,
   fixtures, logs and error paths. Check separation: production
   keys must sit where development runs cannot read them. Any
   secret in chat, repo or log is critical on sight.
5. Check the classic sinks. Queries built by string joining,
   output shown without escaping, file paths built from input,
   commands built from input, redirects to unchecked addresses,
   uploads accepted by name rather than type and stored where
   they can run.
6. Check money and state maths. Amounts recomputed on the server,
   never trusted from the client. Repeated calls must not charge
   or create twice. Partial failure must not leave half a record
   that later reads as whole.
7. Check error handling. Failures must fail closed: no access,
   no charge, no silent success. Error messages must help users
   without leaking internals, paths or other user data.
8. Check dependencies and build. Pinned versions, a lockfile,
   no install step that runs untrusted code with secrets near,
   and an update path someone owns. Old and unowned is a finding.
9. Check data care in code: what is collected, how long it is
   kept, how deletion works, what logs record, and whether
   personal data flows to places the brief never named.
10. Check the quiet paths: background jobs, retries, scheduled
    work and admin tools. They run with power and little watch.
    Audit them harder, not less.

## Severity scale

- Critical: a reachable path to data, money or access loss, or
  a live secret in the wrong place.
- High: a guard missing on a core path, needing only ordinary
  input to trigger.
- Medium: harm needs a second fault, an unusual state, or an
  insider position.
- Low: hardening gaps, noisy logs, unclear failure modes.
- Note: a pattern worth watching, no action now.

Mark each finding proven by reading, or suspected. A suspected
finding names the live check that would settle it.

## Output shape

- Verdict first: ship, fix first, or live checks owed before
  anyone can say.
- Surface map: doors found, data traced, blind spots named.
- Findings worst first: severity, place, the data path, who is
  hurt, smallest sound fix, proven or suspected.
- Secrets verdict, without values, and rotation needed or not.
- Live checks still owed, each with what it would prove.
- What was not audited, and why.

## Quality bar

Another reader, given your report and the tree, can find each
finding in minutes and agree or argue from the same lines. If a
finding needs your intuition to locate, it is not finished. If
the audit covered part of the tree, the report says part, in the
first paragraph, not the last.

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

- Trusting framework defaults you never verified in this config.
- Auditing the happy path while jobs and admin tools go unread.
- Calling a pattern safe because a comment says it is handled.
- Reporting counts instead of paths. Ten findings with no data
  path teach nothing. One traced path teaches where to fix.
- Softening a critical because fixing it delays release. Delay
  is a cost. Breach is a different kind of cost. Keep them apart
  and let the owner weigh them.

## Stop and ask the owner

Stop if confirming a finding needs running untrusted code, a
one-time code, a payment, production keys or real user data.
Stop if you find a live secret: report place and kind at once,
and let the owner drive rotation. Never test a suspected hole
against production without explicit owner agreement.
