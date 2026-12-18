# Product Management Pilot

Product Management Pilot is an agent skill collection to help product managers and founders who ship with coding agents decide what to build, build it, have a fresh agent review it, and release it to paying users, with evidence-backed proposals, clickable screens before code, and a release gate the owner signs.

Version 1 covers decide, build, review and release, and the pm-core pack adds discovery, prioritisation, metrics, experiments, roadmap and go-to-market.

## Who it is for

- Product managers, founders and designers who ship with a coding agent and want to decide on evidence, not on chat confidence.
- A solo builder, a small team, or a product team inside a larger company, in any industry and any country.
- People with a new idea, a working app with weak docs, a bug report, or no clear picture of where a product stands.
- People who do not want to review code line by line. You review decisions, screens and evidence. A fresh agent reviews the code.

It works with Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Copilot, Windsurf, or any agent that reads SKILL.md folders, on macOS, Windows or Linux, on any stack. See the user-agnostic section below.

## What you get

- 44 skills in 7 packs. Four you start yourself. The other 40 start on their own when the work matches.
- One proposal artifact before code: research with sources, a jobs map, clickable key screens on labelled sample data, and open decisions each with a recommendation.
- A fresh-agent review loop. The reviewer never saw the build. Rounds repeat until nothing new is above low severity and nothing high or critical remains.
- A release gate you sign, with evidence for every precondition, then proof that the reviewed build is the one serving users.
- Provider-neutral app-stack skills, with a hosted profile and a self-hosted profile as starting points.
- Scripts in the language each job needs: Python 3.9 or later for collection tooling (review wrappers, guardrail hooks, checkers, a doctor check, a trigger-collision check), Node ESM (.mjs) inside a user Node app, one CommonJS (.cjs) owner page test, TypeScript templates copied into a user app, and one single-file HTML owner page. No shell or PowerShell scripts. No keys. The full record is [docs/PARITY.md](docs/PARITY.md).
- Config in your own repository. Nothing phones home. No telemetry. No account with us.

## The 8-step flow

Small work skips straight to build and its check. Complex work takes every step.

| Step | You do | Agents do | Skills |
| --- | --- | --- | --- |
| 1. Start | Say what you have: an idea, an app, a bug, or no clear picture. | Read the repo and your facts. State what is known and what is not. | start-here |
| 2. Proposal | Read the proposal. Decide the open questions. | Research first, mark every claim by kind, build clickable screens on sample data. | propose, competitor-analysis, market-segments, beachhead-segment, value-curve, value-proposition, growth-loops |
| 3. Plan, complex changes only | Approve the plan or cut scope. | Break the change into phases with checks and rollback notes. | propose, delegation, agent-instructions |
| 4. Build | Answer questions that change meaning. Pause for codes, payments and one-way doors. | Build in phases. Tests and docs land with every change. Every fix lands with a test that failed before it. | app-stack pack, test-harness, derive-tests, document-app |
| 5. Fresh-agent review | Read the verdicts. Decide what to fix now. | A reviewer that never saw the build checks each phase and each deploying push, round after round. | code-review, independent-review, intended-vs-implemented, static-audit |
| 6. Your click-through | Click the real screens. Judge what a user sees. | Fix what you find. Run a newcomer pass on key screens. | ui-design, ship-check |
| 7. Release | Sign go or no-go on the evidence. | Check every precondition, promote, and prove the reviewed build is serving. | shipping-artifacts, release-gate, ship-check |
| 8. Real users | Watch what users do. Decide the next round. | Read analytics back, check uptime, draft updates from facts. | product-analytics, uptime-monitoring, product-writing, retro |

## Packs and skills

| Pack | Count | Job | Skills |
| --- | --- | --- | --- |
| product | 8 | Decide what to build, on evidence | start-here, propose, competitor-analysis, market-segments, beachhead-segment, value-curve, value-proposition, growth-loops |
| ai-shipping | 10 | Ship work a fresh reviewer has checked | ship-check, code-review, independent-review, intended-vs-implemented, shipping-artifacts, release-gate, test-harness, document-app, derive-tests, static-audit |
| agent-teams | 1 | Use other agents as peer, builder or reviewer | delegation |
| agent-harness | 6 | Keep the agent setup reliable, owner in the loop | handover, retro, agent-instructions, guardrail-hooks, flight-deck, windows-agent-shell |
| app-stack | 12 | Run a web app for real users, provider-neutral | app-lifecycle, saas-authorization, database-production, auth-production, environments, ui-design, transactional-email, legal-pages, product-analytics, uptime-monitoring, mcp-server, embedded-agents |
| product-writing | 1 | Briefs, decision records, release notes, updates, replies | product-writing |
| pm-core | 6 | Discovery, prioritisation, metrics, experiments, roadmap, go-to-market | discovery, prioritisation, metrics, experiments, roadmap, go-to-market |
| Total | 44 |  |  |

Pack notes:

- product: research before questions. Every claim is marked observed fact with source and date, owner call, inference, or unsupported assumption. The weakest assumption that would change the recommendation is named.
- ai-shipping: only a wording, label or link change may skip a review round, and only with the owner agreeing.
- agent-teams: one session coordinates, another builds, a third reviews. No session reviews its own work.
- agent-harness: a status board that survives context compaction, hard rules turned into hooks, a token budget for instructions, and the Windows traps that break agents.
- app-stack: each skill states the job, the checks and the traps first. Provider steps follow as replaceable adapters. Legal pages are drafts from what the code collects and sends, approved by the owner, not legal advice. Analytics read back what people did, without cookies. Secrets never go in chat. Production keys never sit where development runs can read them.
- product-writing: writes from a fact ledger in your voice. See the user-agnostic section.
- pm-core: the product management core. Discovery evidence logs, prioritisation with trade-offs shown, metrics defined before targets, experiments with kill criteria set first, roadmaps by outcome, and go-to-market tied to evidence.

## The 4 skills you start yourself

| Skill | Pack | Why manual |
| --- | --- | --- |
| start-here | product | The entry point. You say where things stand, or that you do not know. |
| ship-check | ai-shipping | The full pre-release check. Shipping is an owner decision, never a side effect. |
| handover | agent-harness | Ends a session on purpose, with state and the exact next step. |
| retro | agent-harness | Turns one session of lessons into setup changes, on purpose. |

## Token cost

Only the name and description of each installed skill are carried in every session. A skill full text loads only when it runs.

Measured cost for the full collection: 1,269 estimated tokens, against a cap of 2,350. Per pack: product 193, ai-shipping 311, agent-teams 43, agent-harness 145, app-stack 353, product-writing 36, pm-core 188. Method: `python3 tools/token_cost.py .` counts round(words x 1.33) per skill description, and excludes the four manual skills, whose descriptions are not carried every session. It is an estimate, not a tokenizer count, and it is stated as an estimate wherever the number appears. Installing fewer packs costs less, in proportion. Run the same command on your own installed set to price your combination.

## Install

Full steps, scope choices, update and uninstall are in [docs/INSTALL.md](docs/INSTALL.md). The short version:

| Path | For | First step |
| --- | --- | --- |
| One prompt | Any coding agent | Paste the install prompt from the install guide and let the agent pick its path. |
| Marketplace | Claude Code | Add the marketplace once, install packs at project, local or user scope, turn on auto-update by hand if you want it. |
| Plugins | Codex | Add the marketplace, then install packs from the plugin list. |
| Skills CLI | Cursor, Gemini CLI, OpenCode, Copilot, Windsurf and others | Install skill folders with the skills CLI and pick your agents. |
| Copy by hand | Any agent, any operating system | Download a pack zip or the full-collection zip from the release, copy the skill folders, restart the agent. |

Start with the product and ai-shipping packs if you are not sure. After installing, run the doctor check from the install guide. If you already run other skills, run the trigger-collision check too. It flags two installed skills claiming the same work.

## Your first prompt

| What you have | First prompt |
| --- | --- |
| An idea | Use start-here. I have an idea: [one or two sentences]. Here is what I know so far: [facts, links, numbers]. |
| An app without docs | Use start-here. This repo is a working app with no useful docs. Tell me where things stand and what to check before anyone else uses it. |
| A bug | Use start-here. Users report this bug: [what happens, what should happen, how to trigger it]. |
| No idea where things stand | Use start-here. I do not know where this product stands. Read the repo and tell me what is done, what is risky, and what the next step is. |

A worked example, labelled as invented, is in [WALKTHROUGH.md](WALKTHROUGH.md).

## How it differs from collections written for engineers

Engineer collections assume you read code, know the stack, and judge a diff. This collection assumes you judge decisions, screens and evidence, and that a fresh agent judges the code.

- Decisions come before code, with claims marked by kind and sources attached.
- You click screens on sample data before anyone builds the real thing.
- Review is independent by design. The builder never marks its own work.
- Release is a signed gate with evidence, not a deploy that happened.
- Stack skills teach the job and the traps first. Providers are adapters you can swap.
- Writing keeps facts, numbers and commitments exact, in your voice.

If you are an engineer who wants deeper code-level playbooks, an engineer collection may fit you better. The two can sit side by side. Run the trigger-collision check and keep one owner per job.

## What it will not do

- It will not decide for you. It recommends, shows evidence, and waits at owner decisions.
- It will not ship, release, pay, delete or write to production on its own. One-way doors pause for you.
- It will not invent users, testimonials, numbers or proof. Sample data is labelled as sample data.
- It will not give legal advice. Legal pages are drafts for your review and, where needed, a qualified reviewer.
- It will not lock you to a vendor, an agent, an operating system or a stack.
- It will not impose a house writing style. Your voice and style guide lead.
- It will not replace product discovery with users. Talking to users stays your job in every version.

## What leaves your computer

Nothing leaves your computer because of this collection. There is no telemetry, no account with us, and no phone-home check. Scripts run only when you or your agent runs them, and they need no keys.

Two honest edges: research skills use the web when their job is research, through your agent and its tools. Provider skills talk to providers you chose, with accounts and keys you bring. Keys are entered where a skill says, never in chat. Config lives in your own repository, and defaults are documented and changeable.

## Evidence and limits

Two comparative rounds have been run, 18 December 2026: the
first 6 frozen scenarios, 3 arms, one run per arm; then, after
fixes for the published loss, the same 6 scenarios at 3 reruns
per arm plus 6 PM core scenarios. Blind judging throughout.
Wins shown here, full data including losses in
[evidence/RESULTS.md](evidence/RESULTS.md).

![Comparative results chart](evidence/results-chart.png)

- Round 2, original 6: blind decision quality 4.36 of 5 against
  4.19 for the comparison collection and 4.17 for no collection.
  Act-on picks 23 of 36 against 8. Estimated tokens about half,
  136,210 against 271,055 over 18 runs each.
- Defect catch tied at 45 of 45 seeded defects in round 2, so no
  defect-catch win is claimed. The scenario lost twice in round 1
  scored 5.0 in all three round 2 reruns. A different scenario,
  the stakeholder update, was lost in round 2 and is published
  with its cause.
- Owner questions remain higher than the comparison collection,
  55 against 46 over 18 runs, down from 55 against 51 over 6.
  That bar is not met and is stated, not hidden.
- PM core scenarios: quality 4.75 against 4.50, tokens lower,
  questions lower, seeded defects keyword-counted below the bare
  agent. Single run per arm.

One proof build exists: [examples/proof-build](examples/proof-build/README.md), a clinic appointment waitlist built by following the Pilot flow. It is our own local example, not live, with no users and no payments. Its gate answer is no-go for real use, with reasons.

Limits to know now: twelve scenarios on one model with model
judges is evidence, not general proof. Confidence in a proposal is judgement
on evidence, not a guarantee. A fresh reviewer catches more
defects, not all defects. Provider steps age as providers change
their consoles, so the job, checks and traps come first in every
stack skill.

## User-agnostic, by design

Any product manager, founder or designer can use this on their own product, in any industry, country, currency and team size, with no knowledge of the maintainer or the maintainer's setup.

- Agent-agnostic: any agent that reads SKILL.md folders. Which agent coordinates, builds or reviews is detected or set by you. No assistant name is assumed.
- Stack-agnostic: the hosted profile and the self-hosted profile (Docker on a single server) are starting points a beginner can follow. They are not a required stack. Bring your own accounts and keys.
- No personal rules imposed: product-writing follows your voice sample and your style guide, with formal, plain, technical and brand profiles you configure in your repo. The same split holds for every internal build rule.
- Examples are generic and varied: different roles, industries, countries, currencies, company stages and product types. Nothing assumes one country, a solo founder, a subscription product, or a coding background. Where a skill assumes something, it says so and offers the other path.
- Config lives in your repository. Works offline, except where a skill job is research or a provider you chose.

The acceptance test: a fresh user, on a different agent, operating system and stack, installs from the release and completes the start-here flow on their own product with no maintainer-specific name, rule, default or dead end.

## Roadmap

The product management core pack shipped in version 0.2.0 as
pm-core: discovery, prioritisation, metrics, experiments, roadmap
and go-to-market. Nothing removes a shipped skill without a major
version and a migration note. Next work is driven by evidence:
the open scenario 3 gap, a live install proof on a clean machine,
and fixes users report.

## Contributing

Issues and pull requests are welcome. Keep changes small and atomic. One skill owns one job, and its description states when to use it and what it is not for. New scripts ship with unit tests, a seeded-defect fixture that must be caught, and a clean fixture that must pass untouched. Examples stay generic and varied across roles, industries, countries and currencies. Run the collection validator, the token-cost report and the doctor check before opening a pull request.

## Licence

MIT. Use it, fork it, and ship your own product with it.

Maintainer: Peter Archibong (ArchibongHQ)
