# Evidence results: honest status at version 0.1.0

Date: 18 December 2026, WAT. Version: 0.1.0.

## The short version

No comparative win is claimed. The frozen scenario set exists. The
comparative run has not been run. Anyone reading a claim of better
anywhere else should ask for the run record. There is none yet.

## What exists

- `evidence/SCENARIOS.md`: 6 frozen scenarios, written before tuning.
  A thin-evidence idea, a bug report, an undocumented app with 8 seeded
  defects, a release with 5 seeded blockers, a delegation brief, and a
  stakeholder update with 12 planted commitments. Arms, blind judging,
  the scoring rubric and the caveats are fixed in that file.
- `evidence/results-template.json`: the shape results will take.
- `examples/proof-build/`: one local example built by following the
  Pilot flow, labelled as our own example. Not live, no users, no
  payments. Its release gate answer is no-go for real use.
- `evidence/FRESH-USER.md`: a partial fresh-user check, with its
  limits stated in that file.

## What has not been run

The comparative run against a comparison collection has not been run.
The comparison collection failed a pre-install security scan on the
maintainer machine, with a BLOCK verdict. Installing it, or running
its scripts, needs an explicit instruction from the owner naming that
BLOCK. Until that instruction exists, the comparison arm cannot be
installed here, so the three-arm run in `SCENARIOS.md` cannot start.

That means, plainly:

- No defect catch rate against a comparison collection.
- No blind judging. No judge scores exist, and none are invented here.
- No token cost comparison between collections.
- No win, no loss, no tie. The run has not happened.

The README evidence section says the same. If the run later happens
and this collection loses, the result publishes here and the claim it
loses on is cut.

## Internal smoke checks that were run

These check this collection on its own. They are not a comparison and
prove nothing about any other collection. Run on 18 December 2026,
Linux, Python 3.12.3, Node v24.22.1, on the full tree of 130 files
and 38 skills.

| Check | Command | Result |
| --- | --- | --- |
| Unit tests | `python3 -m unittest discover -s tools/tests` | 29 tests, OK. Includes seeded-defect fixtures that must be caught and clean fixtures that must pass untouched. |
| Validate and prose scan | `python3 tools/validate.py . --ban-dashes` | PASS, no errors. 38 skills: 34 auto, 4 manual. |
| Token cost | `python3 tools/token_cost.py .` | 1,081 estimated tokens against a 2,350 budget. Estimate method: round(words x 1.33) per description, manual skills excluded. |
| Doctor | `python3 tools/doctor.py .` | SUMMARY WARN, 0 fail, 1 warn, 15 ok. The warn: three reviewer tools not on PATH on this machine. One reviewer tool was found. |
| Trigger collisions | `python3 tools/trigger_collisions.py` on all 6 packs | Checked 38 skills, threshold 0.35. PASS, no collisions. |
| Guard fixtures | Inside the unit tests | 11 bad commands blocked, 6 clean commands passed, hook JSON on stdin blocked, gate file allowed a production deploy only after the gate was cleared. |
| Node syntax | `node --check` on every `.mjs` and `.cjs` file | 7 files checked, all pass: 5 `.mjs`, 2 `.cjs`. |
| Owner page test | `node agent-harness/skills/flight-deck/tools/test_owner_page.cjs` | 7 checks passed. |
| Proof build check | `node examples/proof-build/test_waitlist.cjs` | All checks passed. The test reads the logic out of the shipped HTML file. |
| Banned dash grep | Whole tree, both banned dash characters | Count zero. |
| Forbidden terms grep | Whole tree | Owner name only in the allowed owner spots. Install path only in `docs/INSTALL.md`. Company, assistant, source and country terms: zero hits. Detail in `evidence/FRESH-USER.md`. |

## Pre-install scan verdicts for these packs

Each pack was run through a static pre-install security scan gate
before any install claim. Verdicts:

| Pack | Verdict | Score | Findings |
| --- | --- | ---: | --- |
| product | WARN, paused for an owner decision | 41/100, CAUTION | 4: 2 HIGH, 2 MEDIUM (EA2 x2, MP3 x2) |
| ai-shipping | ALLOW | 11/100, SAFE | 2: 2 MEDIUM (EA2 x2) |
| agent-teams | ALLOW | 7/100, SAFE | 1: 1 MEDIUM (EA2 x1) |
| agent-harness | WARN, paused for an owner decision | 25/100, CAUTION | 8: 8 MEDIUM (EA2 x6, MP1 x2) |
| app-stack | WARN, paused for an owner decision | 26/100, CAUTION | 1: 1 HIGH (AS2 x1) |
| product-writing | ALLOW | 20/100, SAFE | 1: 1 HIGH (AR2 x1) |

Three packs ALLOW, three packs WARN, none BLOCK. Coverage was 100
percent and analysis complete on every pack. The WARN packs are not
installed anywhere until the owner approves them by name.

Nothing was installed from these packs on the strength of this scan.
A WARN or BLOCK verdict means the pack is not installed until the
owner decides, and this file records the verdict either way.

## Limits of this evidence

- Smoke checks prove the collection is internally consistent. They do
  not prove the skills make an agent better. Only the frozen scenario
  run can test that, and it has not run.
- Token cost is an estimate from word count, not a tokenizer count.
- The doctor warn depends on the machine. A machine with no reviewer
  tool gets a louder warn, by design, because fresh review cannot run.
- Six scenarios is a small set, and one run per arm would be a single
  sample. The caveats in `SCENARIOS.md` stand.
