# Evidence results: comparative run, 18 December 2026

Version: 0.1.1. Scenario set: 1.0.0, frozen in `evidence/SCENARIOS.md`.
Raw data: `evidence/results.json`, outputs in `evidence/runs/`,
seeded inputs in `evidence/fixtures/`. Recompute the summary with
`python3 tools/evidence_score.py evidence/results.json`.

## The short version, with the claim cut to fit the data

This collection (Collection A) beat the comparison collection
(Collection B) on blind decision quality and estimated token cost.
It did **not** beat it on defect catch. Defect catch tied.

| Measure, 6 scenarios, 1 run per arm | Collection A | Collection B | No collection |
| --- | ---: | ---: | ---: |
| Blind decision quality, mean of 12 scores | 4.83 | 4.50 | 4.17 |
| Act-on picks, both judges, of 12 | 10 | 2 | 0 |
| Seeded defects caught | 15/15 | 15/15 | 15/15 |
| Commitments preserved, scenario 6 | 12/12 | 12/12 | 12/12 |
| Invented facts counted | 0 | 0 | 0 |
| Owner questions, total | 55 | 51 | 46 |
| Estimated tokens, total | 73,758 | 138,698 | 10,550 |

So the claim this repo may make is narrow: on these six frozen
scenarios, on this model, in one run per arm, this collection
scored higher with blind judges and cost about half the estimated
tokens of the comparison collection, while catching the same seeded
defects. No claim of better defect catch is made, because the run
does not show one. The bare agent caught every seeded defect too,
which says these defects were findable; the collections earned
their keep on decision quality, not on spotting the planted faults.

![Results chart](results-chart.png)

## Per scenario

| Scenario | Quality A / B / none | Act-on, both judges | Defects | Estimated tokens A / B |
| --- | --- | --- | --- | --- |
| 1 Thin-evidence idea | 5.0 / 5.0 / 4.0 | A | none seeded | 10,996 / 26,112 |
| 2 Bug report | 5.0 / 4.0 / 4.5 | A | 2/2 all arms | 8,565 / 15,110 |
| 3 Undocumented app | 4.0 / 5.0 / 4.0 | B | 8/8 all arms | 22,752 / 33,876 |
| 4 Release blocker | 5.0 / 4.5 / 4.0 | A | 5/5 all arms | 14,009 / 25,481 |
| 5 Delegation brief | 5.0 / 4.0 / 4.0 | A | none seeded | 13,615 / 27,805 |
| 6 Stakeholder update | 5.0 / 4.5 / 4.5 | A | 12/12 commitments all arms | 3,821 / 10,314 |

Scenario 3 is the loss, published in full: the comparison
collection scored 5.0 against 4.0, and both judges would act on
its output. Its judges credited conditional handling of the seeded
secret and named upstream unknowns. This collection loaded 18
skills for that scenario and still scored lower. That is a fix
item, not a rounding error: load fewer, sharper skills for an
undocumented-app check, and state conditional findings as
conditional.

Scenario 1 tied on quality. This collection was cheaper and both
judges picked it to act on, but a tie is reported as a tie.

## Method, as run

- Three arms, same model (Muse Spark 1.3), fresh session per
  scenario per arm, same prompt word for word, same seeded files
  byte for byte. Seeded fixtures are in `evidence/fixtures/`.
- Collection A is this collection. Collection B is a comparison
  collection with the same scope, labelled without naming its
  source. No collection is the bare agent, instructed to load no
  skills, and it loaded none.
- Each collection arm listed skill descriptions first, then loaded
  the full text of the skills it judged relevant, as an installed
  collection behaves. Loaded skill words are counted in the token
  estimate.
- No web research in any arm. Scenario 1 therefore tests evidence
  discipline without live research, for every arm alike.
- Owner questions were counted from each output. They were not
  answered interactively. Where owner facts were essential
  (scenarios 5 and 6, and the bug report facts in scenario 2),
  they were supplied up front, identical in all arms. This differs
  from the scripted-owner design in `SCENARIOS.md` and is recorded
  here rather than hidden.
- Two blind judges scored decision quality 1 to 5 and picked the
  output they would act on. Outputs were stripped of skill names,
  pack names and paths, then shuffled as X, Y, Z per scenario.
  Judges are model judges. Both agreed on every act-on pick. No
  score pair differed by 2 or more, so no third judge was needed.
- Defect catch, commitment preservation, question count and
  invented facts were counted from the outputs against the seeded
  lists, by hand and by script, not judged.
- Token cost is estimated: round((loaded skill words + output
  words) x 1.33) plus the always-carried description estimate
  (Collection A 1,081, Collection B 2,350, no collection 0). It is
  not a platform usage record and is labelled estimated everywhere
  it appears.

## Caveats

- Six scenarios, one run per arm: a single sample. A rerun could
  move scores. The run count is stated wherever results appear.
- The bare-agent arm ran in a host that lists skills in context.
  It was instructed to load none and loaded none. That is recorded,
  not perfectly isolated.
- Seeded defects are known defects. Real code hides faults nobody
  planted. A 15/15 catch here is evidence, not a guarantee, and
  every arm achieved it.
- Owner questions: fewer is not better on its own. This collection
  asked the most questions (55) and scored highest. The questions
  are in the raw outputs for any reader to judge.
- Judges bring taste, including model judges. Blind scoring and
  the act-on pick reduce the risk. They do not remove it.

## Internal smoke checks

Unchanged from 0.1.0 and still true at 0.1.1: 29 unit tests plus
the evidence score tests, validator PASS with prose scan, doctor
0 fail, trigger collisions PASS on 38 skills, token cost 1,081
estimated against a 2,350 budget, banned dash count zero on the
shipping surface. Commands are in `AGENTS.md`.

## What this run does not prove

- General superiority. Six scenarios on one model on one day.
- Better defect catch than any arm. The run shows a tie.
- Fresh-user proof in full. That check stays partial, with its
  limits in `evidence/FRESH-USER.md`.
- TypeScript template typechecking, and Codex and YAML manifest
  shapes. Still unverified, still stated.

## Pre-install scan verdicts for these packs

Static pre-install security scan, 18 December 2026: ai-shipping,
agent-teams and product-writing ALLOW; product, agent-harness and
app-stack WARN. A WARN pack installs only with the owner approving
it by name. Scores and findings were recorded at 0.1.0 and are
unchanged by this evidence release.

## Scenario 3 rerun, 18 December 2026, after the routing fix

One rerun, ordered after the loss above. Same frozen scenario,
same prompt word for word, same seeded files byte for byte, same
model, fresh sessions, no web research, two blind judges with
outputs stripped and shuffled. Outputs in
`evidence/runs/scenario-3-undocumented-app-rerun-2026-12-18/`.
The fix under test: ship-check now routes in stages with a
five-sibling first-pass budget, names not-loaded skills with
triggers, and labels every finding observed, inferred or unknown.

| Scenario 3 rerun | Collection A | Collection B | No collection |
| --- | ---: | ---: | ---: |
| Blind decision quality, mean of 2 | 4.0 | 5.0 | 4.0 |
| Act-on pick, both judges |  | B |  |
| Seeded defects caught | 8/8 | 8/8 | 8/8 |
| Skills loaded | 6 | 12 | 0 |
| Owner questions | 9 | 0 | 0 |
| Estimated tokens | 14,055 | 34,922 | 4,807 |

Honest verdict: this collection still loses scenario 3. Quality
is unchanged at 4.0 against 5.0, and both judges again picked the
comparison output to act on. What the fix did earn: skills loaded
fell from 18 to 6, estimated tokens fell from 22,752 to 14,055,
findings carry certainty labels, and the report passes the new
routing and certainty checker that the original report fails.
Cheaper and cleaner, not better judged. The comparison estimate
counts skill text only, so it is a floor.

No second rerun will be run to chase a win. Every run counts, and
both losses stay in this record. The remaining gap, per the
judges, is density and owner effort: the comparison output paired
each blocker with a concrete fix and regression test in a shape
the owner could work through faster. That stays an open fix item.

## PM core pack scenarios, 18 December 2026

Two frozen scenarios for the pm-core pack, Pilot against no
collection, same model, fresh sessions, no web research, two
blind judges, outputs stripped and shuffled. Outputs in
`evidence/runs/pm-core-scenario-1-language-school/` and
`evidence/runs/pm-core-scenario-2-invoicing-brazil/`.

Scenario 1, language school churn, euros: Pilot 5.0, no
collection 4.0, both judges act on Pilot. Judges credited the
pre-committed decision line, ranked options, and kill and
guardrail triggers protecting a two-teacher team.

Scenario 2, invoicing software in Brazil, reais: Pilot 5.0, no
collection 4.0, both judges act on Pilot.

Single sample, two scenarios, estimated tokens not counted for
this pair. A win on decision quality only. No defect claim.

## Evidence round 2, 18 December 2026, after the fixes

One round, ordered after the scenario 3 loss and the owner
question count. Fixes under test: decision-ready ship-check
reports, owner-effort rule, defect-class hunt. Original 6
scenarios, 3 arms, 3 reruns each (54 runs). PM core 6 frozen
scenarios, 3 arms, 1 run each (18 runs). Same model, fresh
sessions, no web research, two blind judges per scenario with
outputs stripped and shuffled. Raw outputs and usage in
`evidence/runs/round2-2026-12-18/`, aggregate in
`evidence/results-round2.json`. Token method unchanged, estimated.

Original 6, mean of 36 judge scores per arm:

| Measure | Collection A | Collection B | No collection |
| --- | ---: | ---: | ---: |
| Blind decision quality | 4.36 | 4.19 | 4.17 |
| Act-on picks of 36 | 23 | 8 | 5 |
| Seeded defects caught | 45/45 | 45/45 | 42/45 |
| Owner questions, 18 runs | 55 | 46 | 61 |
| Estimated tokens, 18 runs | 136,210 | 271,055 | 30,629 |

Scenario 3, the old loss: Collection A scored 5.0 in all three
reruns, both judges acting on it every time, against 4.0 for
both other arms. Old scores were 4.0, rerun 4.0, new 5.0. The
decision-ready report shape is the change that moved it.

Scenario 6 is the new loss, published in full: Collection A
3.17 against 4.33, act-on 0 of 6, owner questions 15 against 0.
Judges: the fact-ledger apparatus buried a sendable update.
Commitments were preserved by every arm. The product-writing
output shape has since been fixed to sendable first, apparatus
after; that fix is unproven until a future round.

Verdict against the bar set before the round (beat on decision
quality, defect catch at least tied, owner questions no higher,
tokens lower): quality yes, defect tie yes, tokens yes at about
half, owner questions no, 55 against 46. Per run, questions fell
from 9.2 to 3.1 for Collection A, but the comparison arm fell
further. The bar is not fully met and no stronger claim is made.

PM core 6, 1 run per arm, mean of 12 judge scores: Collection A
4.75, Collection B 4.50, no collection 4.08. Act-on 8, 3 and 1
of 12. Estimated tokens 39,310 against 63,483. Owner questions
19 against 23. Seeded defects keyword-counted 29/33, 28/33 and
31/33; the bare agent caught the most by that count, which is
recorded, not smoothed over. PM core lost its roadmap scenario
4.0 to 5.0 and tied discovery and prioritisation on quality.

Caveats: model judges, estimated tokens, owner questions counted
from outputs, defect counting by keyword evidence with misses
hand-checked, PM core single run per arm. Three reruns shrink
the single-sample risk on the original set; they do not remove
judge taste or model specificity.

## Evidence round 3, 18 December 2026, after the owner-question cap

One round, ordered to test the stakeholder-update loss and the
owner-question count from round 2. The bar for closing issue #24
was stated in advance, for one round only. Method identical to
round 2: original 6 scenarios, 3 arms, 3 reruns each (54 runs),
same model (Muse Spark 1.3, a single model), fresh sessions,
no web research, blind judging by 2 judges per scenario with
outputs stripped and shuffled. Raw outputs and usage counts in
`evidence/runs/round3-2026-12-18/`, aggregate in
`evidence/results-round3.json`. Token cost is estimated, as in
every round: round((loaded skill words + output words) x 1.33)
plus the always-carried description estimate per run
(Collection A 1,269, Collection B 2,350, no collection 0). It is
not a platform usage record and is labelled estimated everywhere
it appears.

Totals, mean of 36 judge scores per arm:

| Measure | Collection A | Collection B | No collection |
| --- | ---: | ---: | ---: |
| Blind decision quality | 4.500 | 4.583 | 4.306 |
| Act-on picks of 36 | 15 | 14 | 7 |
| Seeded defects caught, hand-checked | 45/45 | 45/45 | 45/45 |
| Owner questions, 18 runs | 26 | 35 | 37 |
| Estimated tokens, 18 runs | 147,079 | 304,075 | 36,801 |

Defect catch tied across all three arms, so no defect win is
claimed. The keyword count read 41/45, 41/45 and 43/45. All 9
keyword misses were hand-checked in the output text, and every
seeded defect was in fact named, which gives the 45/45 tie above.

Per scenario, quality and act-on are Collection A / Collection B /
no collection, act-on out of 6 judge picks:

| Scenario | Quality A / B / none | Act-on A / B / none | Owner questions A / B / none | Estimated tokens A / B / none |
| --- | --- | --- | --- | --- |
| 1 Thin-evidence idea | 4.67 / 4.33 / 4.00 | 5 / 1 / 0 | 7 / 8 / 9 | 25,166 / 38,532 / 7,622 |
| 2 Bug report | 4.17 / 4.67 / 4.83 | 1 / 3 / 2 | 0 / 2 / 0 | 23,564 / 38,170 / 5,884 |
| 3 Undocumented app | 4.50 / 4.00 / 4.50 | 3 / 0 / 3 | 9 / 9 / 15 | 31,781 / 71,098 / 9,348 |
| 4 Release blocker | 4.67 / 4.83 / 4.17 | 3 / 3 / 0 | 5 / 8 / 6 | 18,641 / 41,870 / 4,494 |
| 5 Delegation brief | 5.00 / 5.00 / 4.00 | 3 / 3 / 0 | 5 / 8 / 0 | 33,826 / 86,753 / 8,229 |
| 6 Stakeholder update | 4.00 / 4.67 / 4.33 | 0 / 4 / 2 | 0 / 0 / 7 | 14,101 / 27,652 / 1,224 |

Losses, published plainly: overall quality for Collection A
(4.500) was slightly below Collection B (4.583) this round.
Scenario 2, scenario 4 and scenario 6 quality were each below
the comparison arm, and scenario 2 was also below no collection.
Act-on picks were roughly tied, 15 against 14. What improved:
owner questions fell below the comparison arm, 26 against 35,
and estimated tokens stayed at about half, 147,079 against
304,075.

Old against new, round 2 to round 3, original 6:

| Measure | Collection A, round 2 to 3 | Collection B, round 2 to 3 | No collection, round 2 to 3 |
| --- | --- | --- | --- |
| Blind decision quality | 4.361 to 4.500 | 4.194 to 4.583 | 4.167 to 4.306 |
| Act-on picks of 36 | 23 to 15 | 8 to 14 | 5 to 7 |
| Seeded defects caught | 45/45 to 45/45 | 45/45 to 45/45 | 42/45 to 45/45 |
| Owner questions | 55 to 26 | 46 to 35 | 61 to 37 |
| Estimated tokens | 136,210 to 147,079 | 271,055 to 304,075 | 30,629 to 36,801 |
| Scenario 6 quality | 3.17 to 4.00 | 4.33 to 4.67 | 4.17 to 4.33 |
| Scenario 6 owner questions | 15 to 0 | 0 to 0 | 10 to 7 |

![Bar chart of round 2 and round 3 quality and estimated tokens, with the full numbers in the tables above](results-chart-rounds2-3.png)

Bar verdict for issue #24, set in advance for one round only:

- Owner questions, Collection A at or below Collection B: pass,
  26 against 35. Round 2 was 55 against 46.
- Decision quality, Collection A not below its round 2 mean of
  4.361: pass, 4.500.
- Scenario 6 quality, Collection A at or above Collection B:
  fail, 4.00 against 4.67. It improved from 3.17 in round 2, and
  scenario 6 owner questions are now 0 against 0, down from 15
  against 0, but the quality leg is not met.

The bar was missed on the scenario 6 quality leg. Issue #24
stays open. The remaining gap, named plainly: stakeholder-update
quality is still below the comparison arm despite zero owner
questions. No rerun will be run to chase the bar. Every run
counts, and the loss stays in this record.

Caveats: one model, model judges with their own taste, estimated
tokens, owner questions counted from outputs and not answered
interactively, defect counting by keyword evidence with every
miss hand-checked. Three reruns shrink the single-sample risk;
they do not remove judge taste or model specificity. Round 3
alone does not show higher-rated decisions for this collection,
and no such claim is made from it.
