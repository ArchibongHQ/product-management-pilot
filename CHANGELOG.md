# Changelog

All notable changes to this collection are recorded here. Versions
follow semantic versioning: MAJOR for breaking changes, MINOR for
new skills or packs, PATCH for fixes and wording.

## 0.3.3

Evidence round 3 published: original 6 scenarios at 3 reruns per
arm, blind judging, all 54 run outputs and usage counts in the
evidence folder. Owner questions fell below the comparison
collection, 26 against 35, and estimated tokens stayed at about
half, 147,079 against 304,075. Decision quality was slightly
below the comparison collection this round, 4.500 against
4.583, with act-on picks roughly tied at 15 against 14 of 36.
Defect catch tied at 45 of 45 for all three arms after
hand-checking every keyword miss, so no defect win is claimed.
The stakeholder update improved, quality 3.17 to 4.00 and owner
questions 15 to 0, but stayed below the comparison collection
at 4.67. The bar set in advance for closing issue #24 was
missed on that leg, so issue #24 stays open. The README claim
is cut to rounds 2 and 3 combined. No skill changes. The
fresh-install checker now allows the repository slug in the
README as an owner spot for the handle only, which fixes the
fresh-install CI jobs that went red after the v0.3.2 release.
In-person
fresh-user proof on Windows or macOS (issue #8) still needs a
person.

## 0.3.2

Owner questions capped at three. Fifteen question-heavy skills now
ask at most three owner questions, batch the rest with defaults,
and carry assumptions in sendable drafts instead of blocking on
questions. The ship-report checker enforces the cap. CI now proves
a fresh install from the published release zip by the documented
copy route on Windows, macOS and Ubuntu, with a checker for the
copied install. README brought to the master template standard.
Open limits stay open: the stakeholder-update loss from evidence
round 2 (issue #24) is not yet retested, and in-person fresh-user
proof on Windows or macOS (issue #8) still needs a person.

## 0.3.1

Evidence round 2 published: original 6 scenarios at 3 reruns per
arm plus 6 PM core scenarios, blind judging. Quality and token
wins held, defect catch tied, owner questions bar not met,
scenario 6 loss published. Product-writing output shape fixed to
sendable first, apparatus after, unproven until a future round.

## 0.3.0

Decision-ready reports and field proof. Ship-check gained an
assessment mode with verdict and owner decisions first, blockers
paired with fix and test lines, and owner questions batched with
defaults, enforced by the report checker. Owner-effort rule across
15 question-heavy skills. Defect-class hunt in review skills with
a checker script for the machine-checkable subset. CI matrix
across Ubuntu, Windows and macOS with Python 3.9 and 3.12. Live
Codex install proven in a clean home after fixing the marketplace
source field. Two more fresh-user personas from the published zip.
Frozen PM core evidence scenarios added, not yet run at release.

## 0.2.0

PM core pack: discovery, prioritisation, metrics, experiments,
roadmap and go-to-market. 44 skills in 7 packs, token cost 1,269
estimated. Experiments carries a Python record checker with
seeded tests. Two blind evidence scenarios against no collection,
both won 5.0 to 4.0, published in evidence. Security scan of the
new pack: ALLOW, score 0, after removing Python bytecode the
test run had created.

## 0.1.7

Proof build decided local. Live hosting checked: every public
route needs an account, a domain or spend, none worth it for a
labelled example with a no-go gate. Decision recorded in the
example README.

## 0.1.6

Fresh-user proof from the published release zip, new persona,
different country, currency, industry and agent shape. Eight
dead ends and misfits found and fixed: install guide unzip,
project folder, role list, idea-stage pack choice, Python check
wording, Codex copy destination, doctor copied-install warning,
start-here agent prompt, country and currency carry-over, and a
routing tie-breaker. Proof record in evidence. Live Codex install
on a clean machine stays an honest limit.

## 0.1.5

TypeScript templates typechecked. A strict tsconfig sits beside
the embedded-agents templates and CI runs pinned TypeScript
5.9.3 against it. The check found one real error: the redaction
helper rejected the audit record type. Fixed at cause by
widening the generic constraint, no runtime behaviour change.
Templates now typecheck clean with no installs.

## 0.1.4

Codex shapes verified against the official Codex documentation
and shipped: `.codex-plugin/plugin.json` in every pack and
`.agents/plugins/marketplace.json` at the root. The manual skill
agent files match the documented invocation policy shape. The
validator checks Codex manifest name, required fields and skills
path, with seeded tests. A live Codex install stays with the
fresh-user proof, stated in the install guide.

## 0.1.3

Ship-check routing budget and certainty labels, after the
scenario 3 evidence loss. Staged loading, at most five sibling
skills on the first pass, not-loaded skills named with triggers,
every finding labelled observed, inferred or unknown. A Python
report checker carries both rules with seeded tests. Scenario 3
was rerun once on all arms and lost again, cheaper: skills loaded
18 to 6, estimated tokens 22,752 to 14,055, quality unchanged.
Both losses stay published in the evidence folder.

## 0.1.2

Copied-alone fix for the app-stack pack. Each of its 12 skills now
carries the hosted and self-hosted profiles in its own references
folder, so a single skill folder copied alone keeps working. The
pack-level profile files are removed. The validator now fails any
SKILL.md whose relative references resolve outside its own skill
folder, with seeded tests for the broken and clean shapes.

## 0.1.1

Comparative evidence run published: 6 frozen scenarios, 3 arms,
blind judging, raw data and seeded fixtures in the evidence
folder. Decision quality and estimated token wins claimed narrowly
in the README with a chart. Defect catch tied, no win claimed
there. One scenario loss published in full.

## 0.1.0

First public release. Six packs, 38 skills, the tools folder with
its tests, install, spec and language parity docs, the frozen
evidence scenarios with an honest results status, a partial
fresh-user check, and one labelled local proof build.
Version 1 covers decide, build, review and release. A product
management core pack is planned for 1.1.
