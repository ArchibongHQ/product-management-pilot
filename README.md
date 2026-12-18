<!-- master-readme-template: skill variant with optional rich blocks, adopted 2026-12-18 -->

# Product Management Pilot

Product Management Pilot is an agent skill collection to help product managers and founders who ship with coding agents decide what to build, build it, have a fresh agent review it, and release it to paying users, with evidence-backed proposals, clickable screens before code, and a release gate the owner signs.

**Status:** v0.3.3, released 18 December 2026. 44 skills in 7 packs, 4 of them manual. Always-carried cost 1,269 estimated tokens. [Install](#install) · [Packs and skills](#packs-and-skills) · [Evidence and limits](#evidence-and-limits) · [What leaves your computer](#what-leaves-your-computer) · [Changelog](CHANGELOG.md) · [Releases](https://github.com/ArchibongHQ/product-management-pilot/releases)

**New in v0.3.3:** evidence round 3 published in full. Owner questions are now below the comparison collection (26 against 35) and estimated tokens stayed at about half, but decision quality was slightly below it this round (4.50 against 4.58) and the stakeholder-update bar was missed, so issue #24 stays open. No skill changes. Detail in [CHANGELOG.md](CHANGELOG.md). This line is updated at each release or removed.

Version 1 covers decide, build, review and release, and the pm-core pack adds discovery, prioritisation, metrics, experiments, roadmap and go-to-market.

## The short version

Four questions decide whether this collection fits your work:

- **What should we build, and what is the evidence?** You get one proposal before code: research with sources, claims marked by kind, a jobs map, clickable key screens on labelled sample data, and open decisions each with a recommendation.
- **Who checks the code if I do not read code?** A fresh agent that never saw the build reviews each phase, round after round, until nothing new is above low severity and nothing high or critical remains.
- **When is it safe to release?** You sign a release gate with evidence for every precondition, then get proof that the reviewed build is the one serving users.
- **What does it cost me in context and lock-in?** 1,269 estimated tokens carried per session for the full set, less for fewer packs. Config lives in your repository. No telemetry, no phone-home, no account with us.

You give it an idea, a working app, a bug report, or an honest "I do not know where this stands". You get back decisions, screens and evidence to judge. A fresh agent judges the code.

## Who it is for

- Product managers, founders and designers who ship with a coding agent and want to decide on evidence, not on chat confidence.
- A solo builder, a small team, or a product team inside a larger company, in any industry and any country.
- People with a new idea, a working app with weak docs, a bug report, or no clear picture of where a product stands.
- People who do not want to review code line by line. You review decisions, screens and evidence.

**Who it is not for:**

- Engineers who want deep code-level playbooks for a stack they already know. An engineer collection may fit you better. The two can sit side by side: run the trigger-collision check and keep one owner per job.
- Anyone who wants the agent to decide, ship, pay or delete without them. Owner decisions and one-way doors pause for you by design.
- Anyone who wants proof of product success. This collection improves how decisions are made and checked. It does not guarantee users, revenue or a correct call.

## Current status

Last verified: 18 December 2026, against release v0.3.3.

| Area | State | Notes |
| --- | --- | --- |
| 7 packs, 44 skills | Shipped | Counts and manual skills in [Packs and skills](#packs-and-skills), checked by `tools/validate.py` |
| Codex plugin install | Proven live | All 7 packs installed and enabled in a clean, isolated home, 18 December 2026. See [Works with](#works-with) |
| Claude Code marketplace | Shape-verified | Manifests follow the marketplace shape and pass the validator. A live install on a clean machine is not yet claimed |
| Copied skill folders | Proven in CI and simulation | CI downloads the published zip and installs by the documented copy route on Windows, macOS and Ubuntu. Fresh-user runs are labelled simulated. In-person proof is still owed. See [evidence/FRESH-USER-PROOF.md](evidence/FRESH-USER-PROOF.md) |
| Comparative evidence | Published, with losses | Three rounds, blind judging, full data in [evidence/RESULTS.md](evidence/RESULTS.md) |
| Proof build | Local example, gate says no-go | Labelled as our own example, not live, no users, no payments. See [examples/proof-build](examples/proof-build/README.md) |

Anything not in this table as shipped or proven should be read as planned, not done. The roadmap at the end separates next work from shipped work.

## Works with

Only the proof we have is claimed. A documented install path is not the same as a live install we ran.

| Agent or host | How it loads | Proof state |
| --- | --- | --- |
| Codex | Plugin marketplace, packs installed from the plugin list | Live install proven in an isolated home, 18 December 2026: all 7 packs listed, installed and enabled, 44 skills in the plugin cache, manual skills kept manual |
| Claude Code | Marketplace, packs at project, local or user scope | Shape-verified: marketplace and pack manifests follow the documented shape and pass `tools/validate.py`. Live behaviour on a clean machine is not claimed here |
| Any agent that reads SKILL.md folders | Copied skill folders, or the skills CLI | Copied-folder path proven in CI from the published zip on Windows, macOS and Ubuntu, plus simulated fresh-user runs. In-person proof still owed. Cursor, Gemini CLI, OpenCode, Copilot and Windsurf are named in the install guide as skills-CLI targets; a live install in each is not claimed |

Scripts need Python 3.9 or later for collection tooling, Node for the scripts that run inside your own Node app, and a TypeScript app for the copied templates. The collection runs on macOS, Windows and Linux, on any stack. Why each language is used is recorded in [docs/PARITY.md](docs/PARITY.md).

## Install

Pick one path. Every path installs the same packs. Start with `product` and `ai-shipping` if you are not sure. If you only have an idea and no code yet, install `product` alone first. Full steps, scope choices, update and uninstall are in [docs/INSTALL.md](docs/INSTALL.md).

### Path 1: one prompt, any coding agent

Paste this into your agent and let it pick the path for your setup:

```text
Install Product Management Pilot from ArchibongHQ/product-management-pilot.
Detect which agent you are and use the matching path in docs/INSTALL.md.
Install the product and ai-shipping packs first, at project scope unless
I say otherwise. Then run the doctor check and show me the result.
Do not ask me for any key, token or password in chat.
```

### Path 2: marketplace, Claude Code

1. Add the marketplace once: `/plugin marketplace add ArchibongHQ/product-management-pilot`
2. Install a pack: `/plugin install product@product-management-pilot`. Replace `product` with any pack name: `product`, `ai-shipping`, `agent-teams`, `agent-harness`, `app-stack`, `product-writing`, `pm-core`.
3. Choose scope at install time or in the plugin manager: project (shared with the repo), local (this repo, this machine), or user (every project on this machine).
4. Auto-update stays off until you turn it on in the plugin manager. Leave it off if you prefer to read release notes first.
5. Check what is installed: `/plugin list`, then run the doctor check below.

### Path 3: plugins, Codex

```bash
codex plugin marketplace add ArchibongHQ/product-management-pilot
codex plugin list
codex plugin add product@product-management-pilot
```

Repeat the last command per pack. If your Codex version does not list the packs, open an issue with your Codex version. The install guide records the version and date of the proven live install.

### Path 4: skills CLI, other SKILL.md agents

Needs Node.js, because it runs through `npx`:

```bash
npx skills add ArchibongHQ/product-management-pilot
```

Pick the packs or single skills you want when the CLI asks, and pick the agents to install into. Re-run the same command to add more later. Check your CLI version's help for exact flags, since they change. The rule that does not change is one folder per skill, with `SKILL.md` inside.

### Path 5: copy by hand, per-pack zip or full-collection zip

This path needs no marketplace and no CLI. It works on any operating system.

1. Download a per-pack zip, for example `product-management-pilot-product-0.3.3.zip`, or the full-collection zip `product-management-pilot-0.3.3.zip`, from the [releases page](https://github.com/ArchibongHQ/product-management-pilot/releases). Unzip it anywhere. The extracted folder is the collection, not your project.
2. Make a folder for your idea or product if you do not have one, and open your agent there.
3. Copy the skill folders you want into that project's skills directory. Inside the extracted collection, each pack folder holds a `skills/` folder, and each skill is one folder inside that. For the product pack alone, copy the folders inside `product/skills/`. Copy the whole folder, including any `references/` and `scripts/` inside it. Common destinations: `.claude/skills/` in a project or `~/.claude/skills/` for Claude Code, `.agents/skills/` in a project for Codex and agents that follow the shared convention.
4. Restart the agent, or start a fresh session, so it reads the new descriptions.
5. Run the doctor check below in its `--copied` form.

### Verify it loaded

Run the doctor, or ask your agent to run it and show you the result. From the extracted collection folder:

```bash
python3 tools/doctor.py .
```

Copied folders by hand? Point the tools at the folder that holds `skills/`:

```bash
python3 tools/doctor.py /path/to/.agents --copied
```

A clean result ends with a `SUMMARY` line: PASS, or WARN when only a reviewer tool is missing or a copied pack holds no Python scripts. Both warnings are harmless. Any failure names the pack or file that failed. If you already run other skills, also run `python3 tools/trigger_collisions.py product ai-shipping agent-teams agent-harness app-stack product-writing pm-core`. It flags two installed skills claiming the same work, so you keep one owner per job. On Windows the Python command is often `python`, not `python3`.

## Your first prompt

| What you have | First prompt |
| --- | --- |
| An idea | Use start-here. I have an idea: [one or two sentences]. Here is what I know so far: [facts, links, numbers]. |
| An app without docs | Use start-here. This repo is a working app with no useful docs. Tell me where things stand and what to check before anyone else uses it. |
| A bug | Use start-here. Users report this bug: [what happens, what should happen, how to trigger it]. |
| No idea where things stand | Use start-here. I do not know where this product stands. Read the repo and tell me what is done, what is risky, and what the next step is. |

A worked example, labelled as invented, is in [WALKTHROUGH.md](WALKTHROUGH.md).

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

Grouped by stage of the journey, decide to release, then the product management core.

| Pack | Stage | Count | Job | Skills |
| --- | --- | --- | --- | --- |
| [product](product/README.md) | Decide | 8 | Decide what to build, on evidence | start-here, propose, competitor-analysis, market-segments, beachhead-segment, value-curve, value-proposition, growth-loops |
| [ai-shipping](ai-shipping/README.md) | Build, review, release | 10 | Ship work a fresh reviewer has checked | ship-check, code-review, independent-review, intended-vs-implemented, shipping-artifacts, release-gate, test-harness, document-app, derive-tests, static-audit |
| [agent-teams](agent-teams/README.md) | Build | 1 | Use other agents as peer, builder or reviewer | delegation |
| [agent-harness](agent-harness/README.md) | Every session | 6 | Keep the agent setup reliable, owner in the loop | handover, retro, agent-instructions, guardrail-hooks, flight-deck, windows-agent-shell |
| [app-stack](app-stack/README.md) | Build and run | 12 | Run a web app for real users, provider-neutral | app-lifecycle, saas-authorization, database-production, auth-production, environments, ui-design, transactional-email, legal-pages, product-analytics, uptime-monitoring, mcp-server, embedded-agents |
| [product-writing](product-writing/README.md) | Every stage | 1 | Briefs, decision records, release notes, updates, replies | product-writing |
| [pm-core](pm-core/README.md) | Decide and learn | 6 | Discovery, prioritisation, metrics, experiments, roadmap, go-to-market | discovery, prioritisation, metrics, experiments, roadmap, go-to-market |
| Total |  | 44 |  |  |

Pack notes:
- product: research before questions, claims marked by kind, weakest assumption named.
- ai-shipping: a wording, label or link change may skip a review round, and then with the owner agreeing.
- agent-teams: one session coordinates, another builds, a third reviews. No session reviews its own work.
- agent-harness: status board that survives compaction, hard rules as hooks, instruction token budget, Windows traps.
- app-stack: job, checks and traps first, provider adapters after, hosted and self-hosted profiles as starting points. Legal pages are owner-approved drafts, not legal advice. Analytics without cookies. Secrets never in chat, production keys apart from development.
- product-writing: writes from a fact ledger in your voice.
- pm-core: evidence logs, trade-offs shown, metrics before targets, kill criteria set first, roadmaps by outcome, go-to-market tied to evidence.

Scripts use the language each job needs: Python 3.9 or later for collection tooling (review wrappers, guardrail hooks, checkers, a doctor check, a trigger-collision check), Node ESM (.mjs) inside a user Node app, one CommonJS (.cjs) owner page test, TypeScript templates copied into a user app, and one single-file HTML owner page. No shell or PowerShell scripts. No keys. The full record is [docs/PARITY.md](docs/PARITY.md).

### The 4 skills you start yourself

| Skill | Pack | Why manual |
| --- | --- | --- |
| start-here | product | The entry point. You say where things stand, or that you do not know. |
| ship-check | ai-shipping | The full pre-release check. Shipping is an owner decision, never a side effect. |
| handover | agent-harness | Ends a session on purpose, with state and the exact next step. |
| retro | agent-harness | Turns one session of lessons into setup changes, on purpose. |

The other 40 start on their own when the work matches. The manual four carry `disable-model-invocation: true` and, for hosts that read it, `allow_implicit_invocation: false`, so an agent cannot start them for you.

### Token cost

Only the name and description of each installed skill are carried in every session. A skill full text loads only when it runs.

Measured cost for the full collection: 1,269 estimated tokens, against a cap of 2,350. Per pack: product 193, ai-shipping 311, agent-teams 43, agent-harness 145, app-stack 353, product-writing 36, pm-core 188. Method: `python3 tools/token_cost.py .` counts round(words x 1.33) per skill description, and excludes the four manual skills, whose descriptions are not carried every session. It is an estimate, not a tokenizer count, and it is stated as an estimate wherever the number appears. Installing fewer packs costs less, in proportion. Run the same command on your own installed set to price your combination.

## What it will not do

Each refusal names the mechanism that enforces it, and where the mechanism is a rule rather than code, it says so.

| It will not | Enforcing mechanism |
| --- | --- |
| Start the manual four for you, or treat shipping as a side effect | `disable-model-invocation: true` in start-here, ship-check, handover and retro, plus `allow_implicit_invocation: false` for hosts that read it. The validator reports each manual skill and excludes its description from the always-carried token total |
| Decide for you | Proposal and ship-check formats put owner decisions first, each with a recommendation and a default. `tools/check_ship_report.py` fails a ship report with no verdict first, too many owner questions, or a critical or high finding with no fix and test line |
| Review its own work | `tools/review_wrapper.py` runs a fresh reviewer tool you configure and fails loudly when none is available, instead of passing silently |
| Ship, pay, delete or write to production on its own | Release is a signed gate in ship-check and release-gate. `tools/guard_one_way_doors.py` is a hook you can enable to block destructive commands, and a production deploy then needs a gate file to exist. Hooks are examples you review and enable yourself, never turned on for you |
| Invent users, testimonials, numbers or proof | Sample data is labelled as sample data. Evidence scenarios are frozen before a scored run, results are published with losses, and `tools/evidence_score.py` recomputes the summary from the raw results file. `tools/check_sources.py` checks cited sources are well formed and not stale |
| Claim a win the data does not show | The evidence rules in [evidence/RESULTS.md](evidence/RESULTS.md): tied results are stated as tied, unmet bars are stated as unmet, and the claim is cut to fit the data |
| Give legal advice | legal-pages drafts from what the code collects and sends, for owner approval and, where needed, a qualified reviewer. The skill states this boundary in its own text |
| Lock you to a vendor, an agent, an operating system or a stack | Provider steps are replaceable adapters after the job, checks and traps. Config lives in your repository, with documented defaults you can change |
| Impose a house writing style | product-writing follows your voice sample and style guide, with profiles you configure in your repo |
| Replace product discovery with users | discovery keeps an evidence log from real users. Talking to users stays your job in every version |
| Phone home or collect telemetry | No telemetry code, no account, no update check in the collection. Scripts run locally and need no keys. See the table below |

## What leaves your computer

Nothing leaves your computer because of this collection itself. There is no telemetry, no account with us, and no phone-home check.

| Destination | What is sent | When | How to stop it |
| --- | --- | --- | --- |
| Nowhere, by the collection | Nothing. No usage data, no install ping, no update check | Never | Not applicable |
| The web, through your agent | Research queries your agent makes when a skill job is research, through tools you already use | When you ask for research-backed work | Do not ask for research, or restrict your agent's web tools |
| Providers you chose | Whatever a provider skill sends to that provider, under your account and keys | When you run a provider skill, for example email, analytics or hosting setup | Do not install that pack, or do not run that skill. Keys are entered where the skill says, never in chat |
| URLs you list | A request to each URL in a sources file you pass | When you run `tools/check_sources.py --online`, and then for the listed URLs | Leave `--online` off. Offline is the default |
| Your reviewer tool | The review brief, on standard input to a tool on your machine | When you run `tools/review_wrapper.py` with a reviewer you configured | Do not run it, or configure a local reviewer |

Config lives in your own repository. An example with documented defaults is [tools/config.example.json](tools/config.example.json). Copy it, change the defaults, and pass it with `--config` where a tool accepts one.

## Evidence and limits

Three comparative rounds have been run, 18 December 2026: the
first 6 frozen scenarios, 3 arms, one run per arm; then, after
fixes for the published loss, the same 6 scenarios at 3 reruns
per arm plus 6 PM core scenarios; then the same 6 scenarios at
3 reruns per arm again, after owner questions were capped at
three. Blind judging throughout, one model. The numbers below
show rounds 2 and 3 together, because round 3 alone does not
support the round 2 claim. Full data including losses in
[evidence/RESULTS.md](evidence/RESULTS.md).

![Bar chart of round 2 and round 3 blind decision quality and estimated tokens for this collection, the comparison collection and no collection, with the full numbers in evidence/RESULTS.md](evidence/results-chart-rounds2-3.png)

- Round 2, original 6: blind decision quality 4.36 of 5 against
  4.19 for the comparison collection and 4.17 for no collection.
  Act-on picks 23 of 36 against 8. Owner questions 55 against
  46. Estimated tokens about half, 136,210 against 271,055
  over 18 runs each.
- Round 3, original 6: blind decision quality 4.50 against 4.58
  for the comparison collection and 4.31 for no collection, so
  slightly below the comparison collection this round. Act-on
  picks 15 of 36 against 14, roughly tied. Owner questions 26
  against 35, now below the comparison collection. Estimated
  tokens about half, 147,079 against 304,075 over 18 runs each.
- Rounds 2 and 3 together: quality roughly even, 4.43 against
  4.39 over 72 judge scores each. Act-on picks 38 against 22 of
  72. Owner questions equal, 81 each over 36 runs. Estimated
  tokens about half, 283,289 against 575,130. That is the claim
  the combined data supports. No higher-rated-decisions claim
  is made from round 3 alone.
- Defect catch tied at 45 of 45 seeded defects for both
  collections in rounds 2 and 3, and for no collection too in
  round 3 after hand-checking every keyword miss, so no
  defect-catch win is claimed. The stakeholder-update scenario
  lost in round 2 improved in round 3, quality 3.17 to 4.00 and
  owner questions 15 to 0, but stayed below the comparison
  collection at 4.67. The bar set for closing that issue was
  missed on that one leg, and
  [issue #24](https://github.com/ArchibongHQ/product-management-pilot/issues/24)
  stays open.
- PM core scenarios, round 2 only: quality 4.75 against 4.50,
  tokens lower, questions lower, seeded defects keyword-counted
  below the bare agent. Single run per arm.

One proof build exists: [examples/proof-build](examples/proof-build/README.md), a clinic appointment waitlist built by following the Pilot flow. It is our own local example, not live, with no users and no payments. Its gate answer is no-go for real use, with reasons.

Limits to know now: twelve scenarios on one model with model
judges is evidence, not general proof. Confidence in a proposal is judgement
on evidence, not a guarantee. A fresh reviewer catches more
defects, not all defects. Provider steps age as providers change
their consoles, so the job, checks and traps come first in every
stack skill.

## User-agnostic, by design

Any product manager, founder or designer can use this on their own product, in any industry, country, currency and team size, with no knowledge of the maintainer or the maintainer's setup.

- Agent-agnostic: any agent that reads SKILL.md folders. Coordinator, builder and reviewer roles are detected or set by you. No assistant name is assumed.
- Stack-agnostic: hosted and self-hosted profiles are starting points, not a required stack. Bring your own accounts and keys.
- No personal rules imposed: product-writing follows your voice and style guide, with profiles you configure in your repo.
- Examples are generic and varied across roles, industries, countries, currencies, stages and product types. Where a skill assumes something, it says so and offers the other path.
- Config lives in your repository. Works offline, except research or a provider you chose.

The acceptance test: a fresh user, on a different agent, operating system and stack, installs from the release and completes the start-here flow on their own product with no maintainer-specific name, rule, default or dead end.

## Go deeper

By reader job, not by folder:

- **Install, update or uninstall:** [docs/INSTALL.md](docs/INSTALL.md), every path, scope choice and the doctor check.
- **See the whole flow on one invented idea:** [WALKTHROUGH.md](WALKTHROUGH.md), labelled as invented, start to next round.
- **Check the proof yourself:** [evidence/RESULTS.md](evidence/RESULTS.md) for full results with losses, [evidence/FRESH-USER-PROOF.md](evidence/FRESH-USER-PROOF.md) for fresh-user runs and their limits.
- **Read the specification:** [docs/SPEC.md](docs/SPEC.md), packs, trigger rules, token budget method and acceptance bar.
- **Why scripts use the languages they use:** [docs/PARITY.md](docs/PARITY.md), the language record per script.
- **Audit the tools before you run them:** [tools/README.md](tools/README.md), what each checker and guard does.
- **Report a security problem:** [SECURITY.md](SECURITY.md), private reporting, supported versions.
- **Contribute:** [CONTRIBUTING.md](CONTRIBUTING.md), branch, commit and check rules.
- **What changed in each release:** [CHANGELOG.md](CHANGELOG.md).

Repository map, for readers auditing before they trust:

```text
product/ ai-shipping/ agent-teams/ agent-harness/
app-stack/ product-writing/ pm-core/   the 7 packs, skills/<name>/SKILL.md each
tools/                                 checkers, guards, doctor, tests
docs/                                  INSTALL.md, SPEC.md, PARITY.md
evidence/                              frozen scenarios, results, chart
examples/proof-build/                  labelled local example, not live
.claude-plugin/marketplace.json        marketplace listing the 7 packs
AGENTS.md                              rules for agents working in this repo
```

## Roadmap

Current release: **v0.3.3** (18 December 2026). The product management core pack shipped in version 0.2.0 as pm-core. Nothing removes a shipped skill without a major version and a migration note.

**Next:** work driven by evidence, including the stakeholder-update quality gap that kept issue #24 open after round 3, a live install proof on a clean machine for the marketplace path, and fixes users report.

**Not planned:** telemetry, an account with us, a hosted service you must use, or a house writing style. Each would break a promise made above.

Version history lives in [CHANGELOG.md](CHANGELOG.md) and the [releases page](https://github.com/ArchibongHQ/product-management-pilot/releases), not in this README.

## Community and support

There is no discussion forum and no sponsor programme, so neither is linked here. If either ever exists, it will be linked from this section with its rules. Sponsorship, if it is ever offered, would buy labelled visibility and never influence over the roadmap, the evidence or the skills.

The public channel is [GitHub issues](https://github.com/ArchibongHQ/product-management-pilot/issues). Open an issue with your agent and its version, the collection version, the pack and skill involved, the prompt you used, and what happened instead of what you expected. Support is provided by the maintainer as time allows. No response-time promise is made, because none is staffed.

Security reports go through [SECURITY.md](SECURITY.md), never a public issue with exploit detail.

This README is in English. Translations will be added when a person or a checked process can keep them current. A stale translation is worse than none.

## Contributing

Issues and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). The short version:

1. Open or claim an issue before large changes, so work is not duplicated. For a behaviour change, include a prompt that shows the problem and the improved result.
2. Branch from `main`: `feat/`, `fix/`, `docs/` or `refactor/`. Keep commits small, one logical unit each, in Conventional Commits form, and sign them.
3. One skill owns one job. Its description states when to use it and what it is not for. Examples stay generic and varied across roles, industries, countries and currencies.
4. Every script change ships with tests: a seeded-defect case that must be caught and a clean case that must pass untouched. Never weaken a test or a gate to get green.
5. Run the checks, then open the pull request against `main` with a summary of what changed and why, plus `Closes #n` where an issue exists. Merge happens on green.

```bash
python3 -m unittest discover -s tools/tests
python3 tools/validate.py . --ban-dashes
python3 tools/token_cost.py .
python3 tools/doctor.py .
python3 tools/trigger_collisions.py product ai-shipping agent-teams agent-harness app-stack product-writing pm-core
```

## Legal

Four plain points, then the licence:

- **Your data stays yours.** This collection runs in your agent, in your repository, with your accounts and keys. Nothing is sent to the maintainer.
- **You control the tool and review its output.** Skills recommend and check. Owner decisions, releases, payments and deletions wait for you. Output you ship is output you approved.
- **Third-party terms are yours to follow.** When a skill talks to a provider you chose, that provider's terms, pricing and limits apply to your account. This collection does not grant rights in any provider, agent or marketplace.
- **No outcome is guaranteed.** Evidence is published with its limits. Legal pages are drafts, not legal advice. Nothing here is a promise of users, revenue or correctness.

Code, data and brand, in one line each:

- **Code:** MIT, see Licence below.
- **Data:** the scenarios, results and examples in this repository are published for checking and reuse under the same MIT terms, with sample and invented data labelled as such. Your product data is never collected, so there is nothing of yours to license back.
- **Brand:** no trademark licence is granted, and no trademark claim is made here. Use the name to say truthfully that your product works with this collection. Do not present a fork as this collection.

## Licence

Product Management Pilot is released under the **MIT Licence** (SPDX: `MIT`).

In plain English: you may use, copy, modify, merge, publish, distribute, sublicense and sell copies of it, provided the copyright and permission notices are kept. It comes with no warranty of any kind. The full, binding text, with the copyright holder named, is in [LICENSE](LICENSE).

Use it, fork it, and ship your own product with it.

Maintainer: Peter Archibong (ArchibongHQ)
