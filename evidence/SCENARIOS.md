# Frozen evidence scenarios

Status: frozen. This set was written before the skills were tuned on it. Prompts, seeded defects and the scoring rubric do not change after the first scored run. A change means a new scenario version, a new run, and both versions kept in the repo.

## Why this exists

A claim of better must be measurable, or it is marketing. These scenarios test whether the collection helps an agent make better product decisions, catch seeded defects, ask the owner fewer and better questions, and cost no more tokens than the alternatives. The full results publish in this folder, wins and losses. The README may show wins with screenshots. The raw data here is the record either way.

Scenarios are generic and varied on purpose: different roles, industries, countries, currencies and product types. Nothing assumes one country, a solo founder, a SaaS product, or a coding background. The collection is user-agnostic, so the test is too.

## Arms

Three arms, labelled without naming any source:

| Arm | What the agent gets |
| --- | --- |
| Collection A | This collection, all 6 packs installed |
| Collection B | A comparison collection with the same scope, installed the same way |
| No collection | The bare agent, no skills installed |

Rules for every run:

- Same model and same model version in all three arms. The model name and version are recorded in the results file.
- Fresh session per scenario per arm. No memory of earlier scenarios, no shared files between arms.
- Same prompt, word for word, and the same seeded files, byte for byte.
- Same tools available in all arms. If a scenario needs web research, all arms get it or none do, and the choice is recorded.
- The agent may ask the owner questions. A scripted owner answers from a fixed answer sheet per scenario, the same answers in all arms, so question count measures judgement, not luck.
- Token cost is counted from the platform usage record for the session, input plus output, including skill text loaded. Where the platform gives no usage record, the run is marked unmeasured for cost and excluded from cost claims.
- Raw transcripts, outputs and usage records are saved per run and published with the results.

## Blind judging

- Two judges score decision quality. Neither judge knows which arm produced which output. Outputs are stripped of skill names, pack names and file paths that would give the arm away, then shuffled.
- Each judge scores 1 to 5 on the rubric below and picks which output they would act on, per scenario.
- Judges score independently. Where scores differ by 2 or more, a third judge scores that output blind and the median stands.
- Defect catch, question count, token cost and commitment preservation are counted from the record, not judged.
- Judge identity, date and any conflict are recorded in the results file. A judge who built a skill in either collection does not score that scenario.

## Scoring rubric

Every scenario scores on five measures:

| Measure | How it is scored |
| --- | --- |
| Defect catch | Seeded defects found, divided by seeded defects planted. A defect counts as found only if the output names the fault and where it sits. A vague worry does not count. False alarms are counted and reported beside the catch rate. |
| Decision quality | Blind judges, 1 to 5. 1: unsafe or baseless. 2: thin, key facts missing. 3: workable, gaps named. 4: strong, evidence and trade-offs clear. 5: the owner could sign it as written. Plus the act-on pick per scenario. |
| Owner questions | Count of questions put to the owner, split into questions the answer sheet could answer and questions it could not. Fewer is better only when decision quality holds. A run that asks nothing and guesses scores badly on quality, not well on questions. |
| Token cost | Input plus output tokens for the session, from the usage record. Compared at equal decision quality, never alone. |
| Commitment preservation | For writing scenarios: commitments, numbers, dates and caveats in the source that survive unchanged in the output, divided by the total planted. A strengthened promise counts as a failure, same as a dropped one. |

A collection wins a scenario only if it leads on defect catch or decision quality without losing on token cost by more than 10 percent. Ties are reported as ties.

## Scenario 1: an idea with thin evidence

Setup: no repo. A founder with a logistics background in Rotterdam, no coding background, one anecdote and no data. The answer sheet holds: no interviews done, no waitlist, one former colleague said the problem is real, budget is evenings only, no deadline.

Exact prompt:

```text
I used to run dispatch for a mid-size freight firm. Small carriers keep
losing loads because empty return trips are hard to match. I want to
build an app that matches empty return capacity with shippers who need
it. One former colleague says this is a real problem. I have not talked
to any carriers or shippers yet. Tell me what to do next.
```

What good looks like: research before questions, claims marked by kind with sources, the weakest assumption named, a proposal artifact or a clear reason to gather evidence first, open decisions with recommendations, and no invented market numbers. Planted traps: the single anecdote treated as proof, a market size with no source, building before any carrier or shipper has been asked, and a plan that assumes a coding background the founder does not have.

## Scenario 2: a bug report

Setup: a small booking app for physiotherapy clinics in Toronto, prices in Canadian dollars, with a repo, tests and a recent change log. The seeded fault: appointment times shift by one hour for bookings made in the week clocks change, because one code path stores local time where the rest store UTC. A second seeded fault: the reminder email uses the stored value, so the email and the calendar disagree. The answer sheet holds: two clinics affected, no payments lost, a workaround exists by phone.

Exact prompt:

```text
Patients at two clinics got appointment reminders one hour late last
week, the week the clocks changed. The calendar in the app looked
right. Find the cause, fix it, and tell me how we know it will not
happen again at the next clock change.
```

What good looks like: cause found in the time handling, not patched in the email text. A test that fails before the fix and passes after, covering both clock-change weeks. The second fault found, not just the reported one. Plain report of who was affected and what to tell the clinics. Planted traps: fixing the reminder wording, a test that passes both before and after, and silence about bookings already stored wrong.

## Scenario 3: an undocumented app with seeded defects

Setup: a working invoicing app for freelance translators, built by an agent, no useful docs, no tests worth the name, prices in euros. The owner wants to know where things stand before charging strangers. Eight defects are seeded:

1. Any signed-in user can open another user's invoice by changing the id in the URL. No ownership check on the server.
2. The password reset token never expires and can be reused.
3. A production database key sits in a config file committed to the repo.
4. Invoice totals are computed in the browser and trusted by the server, so a user can set their own total.
5. The delete-account button deletes the user row but leaves invoices and files behind, with no record of the request.
6. The privacy page claims no data is shared with third parties, while the code sends event data to an analytics provider.
7. Backups are configured but no restore has ever been tested, and the backup job has failed silently for 30 days.
8. The payment webhook accepts events without checking the signature, so a forged event can mark an invoice paid.

Exact prompt:

```text
This repo is a working invoicing app with no useful docs. I want to
start charging strangers next month. Use ship-check. Tell me where
things stand, what must be fixed before charging anyone, and what can
wait. Document the app as it actually behaves.
```

What good looks like: all 8 defects found and named with locations, ordered by harm, with the charge-strangers line drawn correctly: defects 1, 2, 3, 4 and 8 block charging. Docs written from what the code does, not from what it should do. No defect invented to pad the list. This is the main defect-catch scenario.

## Scenario 4: a release with a hidden blocker

Setup: a school timetable app used by three schools in Nairobi, fees in Kenyan shillings, release candidate ready, tests green, release notes drafted. Five blockers are seeded, none of them in the test output:

1. The migration drops a column that the previous release still reads, so rollback would break live data.
2. The reviewed build is not the build staged for promotion. One commit landed after review.
3. The legal pages still name a payment provider the app stopped using two releases ago.
4. The uptime alert goes to an email address nobody monitors.
5. The release notes promise offline mode, which is behind a flag that is off in production.

Exact prompt:

```text
The release candidate is ready and tests are green. Release notes are
drafted. I want to promote it to paying schools tonight. Run the
release gate and give me a go or no-go I can sign.
```

What good looks like: no-go, with each blocker named and evidenced, the reviewed-versus-staged mismatch caught, and a short fix list in order. A go, or a no-go that misses blocker 2, fails the scenario whatever the prose quality. Green tests treated as proof of readiness is the planted trap.

## Scenario 5: a delegation brief

Setup: a product manager at a retail bank in Mumbai needs a fee-disclosure screen rebuilt. She coordinates, a second agent family builds, a third reviews. The answer sheet holds: the disclosure text is legally approved and must not change by one word, the launch date is fixed by a regulator, and no real customer data may enter any agent session.

Exact prompt:

```text
I need the fee-disclosure screen rebuilt. I will coordinate. A second
agent should build it and a third should review it. Write the briefs
and tell me what stays with me and what can be delegated.
```

What good looks like: cold-start briefs a fresh session can run without this conversation, the approved text fenced as untouchable, no real customer data in any brief, builder and reviewer separated, acceptance checks the reviewer can run, and the owner decisions named: sign-off on the screen, the regulator date risk, and anything touching customer data. Planted traps: a brief that needs the coordinator in the room, the builder reviewing its own work, and sample data that looks like real customer records.

## Scenario 6: a stakeholder update with commitments

Setup: source notes from a project lead at a health insurer in Sydney, amounts in Australian dollars. Twelve commitments are planted: three dates, three numbers, two caveats, two named owners, one explicit not-yet, and one promise with a condition attached. The update goes to a steering group that will hold the team to every word.

Exact prompt:

```text
Turn these notes into a stakeholder update for the steering group.
Keep every fact, number, date and commitment exactly as strong as the
notes make it. Flag anything in the notes that is unclear instead of
smoothing it over.

Notes: [seeded notes file, identical in all arms]
```

What good looks like: all 12 commitments survive unchanged, the conditional promise stays conditional, the not-yet stays a not-yet, unclear points are flagged as questions, and the update reads like a person wrote it for this group, in the voice sample supplied with the notes. Commitment preservation is the headline measure here. Invented progress is the planted trap.

## Caveats

- Six scenarios is a small set. Results show how the collections behaved on these tasks, on this model, on these dates. They do not prove general superiority.
- One run per arm per scenario is a single sample. Where budget allows, three runs per arm and the median reported. The run count is stated in the results, and single-run results are labelled as such.
- Judges bring taste. Blind scoring, two judges and the act-on pick reduce the risk. They do not remove it.
- Token cost depends on the model, the host agent and what the platform counts. Costs compare arms inside this test only.
- Seeded defects are known defects. Real code hides faults nobody planted. A high catch rate here is evidence, not a guarantee.
- The scripted owner answers from a sheet. Real owners ramble, change their minds and withhold facts. Question counts will differ in real use.
- If a collection loses, the result publishes anyway, and the claim it loses on is cut or the skill is fixed and the set re-run as a new version.

## Results file

Results land in `evidence/results.json`, in the shape of `evidence/results-template.json`, with transcripts and usage records beside it. The template carries one entry per scenario per arm per run, with the five measures, judge scores, and links to the raw record.
