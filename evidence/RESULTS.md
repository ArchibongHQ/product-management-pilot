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
