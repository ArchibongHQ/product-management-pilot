# Fresh-user check: partial, with limits

Date: 18 December 2026, WAT. Version: 0.1.0.

## What this proves and what it does not

This is a partial check, done by hand on the maintainer machine. It
proves the packs copy cleanly, the tools pass on the copied tree, and
the start-here skill routes a generic idea without maintainer-specific
names, rules or dead ends.

It does not prove the full acceptance test. Same operating system and
same agent family as the maintainer here: Linux, Python 3.12.3, Node
v24.22.1. A different operating system, a different agent, a different
stack, and installing from a published release are NOT proven. Those
need a real fresh user on their own machine.

## What was done

Two layouts were copied by hand into a fresh folder, the way a new
user would, with no marketplace and no install command:

1. Pack layout: the 6 pack folders plus `tools/`, copied as folders.
2. Copied-folder layout: all 38 skill folders copied into
   `.agents/skills/`, the shared convention folder an agent reads.

Results:

| Check | Result |
| --- | --- |
| Skill folders copied | 38 folders, 38 `SKILL.md` files |
| Validate, pack layout | PASS, no errors, 1,081 estimated always-carried tokens |
| Doctor, pack layout | SUMMARY WARN, 0 fail, 1 warn, 15 ok. Warn: three reviewer tools not on PATH |
| Validate, copied layout, `--copied` flag | PASS, no errors, same 1,081 estimate |
| Doctor, copied layout, `--copied` flag | SUMMARY WARN, 0 fail, 2 warn, 4 ok. Warns: no Python scripts under the skills folder, reviewer tools missing |

## A dead end this check found, and the fix

The first run failed. Validate and doctor expected a pack manifest
and a pack README, so a copied-folder install, which has neither,
failed both tools. A fresh user following the install guide would hit
that wall after a correct install.

Fix, shipped in this version: both tools take a `--copied` flag that
says the install is skill folders only, so no manifest is expected.
The install guide names the flag. A unit test proves the strict mode
still fails a pack with no manifest, and the copied mode passes the
same folder. The numbers above are from the fixed tools.

## Start-here, followed by hand on a generic idea

Input, invented for this check: a bakery owner in Lisbon, Portugal,
selling in euros, wants online pre-orders for weekend bread. One
regular asked for it. No list, no numbers, no website yet. She does
not code.

Following `product/skills/start-here/SKILL.md` step by step:

- What you brought: an idea, with thin evidence. One customer request
  is an anecdote, not demand.
- Where things stand: recorded, nothing. Built, nothing. Live,
  nothing. Proven, nothing. Checked: the fresh folder held only the
  copied skills, no proposal, no decision record, no status file.
- Next step: propose, which researches first. Before any build, count
  weekend sell-outs for two weeks and ask ten regulars whether they
  would pre-order and prepay. That is evidence she can gather without
  code.
- What would change this: if she already had a waiting list or prepaid
  orders, this would route to a small build instead. The weakest
  assumption is that one request means wider demand.
- Start it with: use propose, with the sell-out counts and the ten
  answers as the evidence base.

No maintainer name, company, country, currency or stack was assumed.
The routing used only what the input gave: Lisbon, euros, no coding
background, thin evidence. Where the skill offered a path, it offered
the no-code evidence step first.

## Forbidden terms grep on the shipping surface

Whole tree, 130 files, case-insensitive, run 18 December 2026:

| Term group | Hits | Where |
| --- | ---: | --- |
| Owner name | 10 | Allowed owner spots only: LICENSE, README maintainer line, AGENTS.md owner line, marketplace owner, 6 pack manifest author fields |
| Owner handle | 14 | The owner spots above, plus the install path in `docs/INSTALL.md` (4 lines) |
| Company name | 0 | Nowhere |
| Assistant name | 0 | Nowhere. Agent-neutral wording throughout |
| Source collection name or author | 0 | Nowhere. No credits, no references |
| Maintainer country or city | 0 | Nowhere. Examples use other countries and currencies |
| Banned dash characters | 0 | Whole tree |

Agent product names (Claude Code, Codex, Cursor and the rest) appear
only where install paths and agent support are described, always as
options among several, never as the assumed agent.

## Limits, again, plainly

- Same operating system and agent family as the maintainer. Windows
  and macOS are not proven by this check.
- No release install. The folders were copied from the working tree,
  not downloaded from a published release.
- No different stack. The proof build is one HTML file. Hosted and
  self-hosted profiles are documented, not proven here.
- One generic idea, routed by hand. That is a reading of the skill,
  not a live agent session in a fresh account.
