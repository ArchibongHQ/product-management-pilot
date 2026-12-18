# Product Management Pilot: specification

Status: v1 specification, frozen before the evidence run. This file ships as `docs/SPEC.md`.

## What this is

Product Management Pilot is an agent skill collection to help product managers and founders who ship with coding agents decide what to build, build it, have a fresh agent review it, and release it to paying users, with evidence-backed proposals, clickable screens before code, and a release gate the owner signs.

The flow has 8 steps: start, proposal, plan for complex changes only, build, fresh-agent review, owner click-through, release, real users. Small work skips straight to build and its check.

## User-agnostic, by design

This collection is built for any user, not for one person or one setup.

- Any product manager, founder or designer can use it on their own product, in any industry, country, currency and team size. No knowledge of the maintainer, the maintainer's companies, products or setup is needed. The owner is named only in the allowed owner spots.
- Agent-agnostic: Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Copilot, Windsurf, or any agent that reads SKILL.md folders. No assistant name is assumed. Which agent coordinates, builds or reviews is detected or set by the user.
- Stack-agnostic: the hosted and self-hosted profiles are starting points a beginner can follow. They are not a required stack. Every stack skill states the job, the checks and the traps first. Provider steps follow as replaceable adapters. Users bring their own accounts and keys, and enter keys where the skill says, never in chat.
- No personal rules are imposed on users. The maintainer's writing rules govern the prose shipped in this repo. They do not become product behaviour. The product-writing skill follows the user's voice and style guide, with style profiles the user sets. The same split holds for every internal build rule: internal rules shape how this repo is built, and only generic, defensible practice shapes what the product tells its users.
- Examples, fixtures and scenarios are generic and varied: different roles, industries, countries, currencies, company stages and product types. Nothing assumes one country, a solo founder, a SaaS product, or a coding background. Where a skill assumes something, it says so and offers the other path.
- Config lives in the user's own repository. Defaults are documented and changeable. Nothing phones home. There is no telemetry and no account with us. The collection works offline, except where a skill's job is research or a provider the user chose.

## Collection structure

```text
product-management-pilot/
  .claude-plugin/marketplace.json   Claude Code marketplace, lists the 7 packs
  product/                          pack: deciding what to build
    .claude-plugin/plugin.json
    skills/<skill-name>/SKILL.md
  ai-shipping/                      pack: shipping work you would sign
  agent-teams/                      pack: other agents as partners
  agent-harness/                    pack: a reliable agent setup
  app-stack/                        pack: running a web app in production
  product-writing/                  pack: product writing from facts
  tools/                            checkers, wrappers, hooks, doctor, tests
  tests/                            unit tests and fixtures for every script
  docs/                             this spec and the install guide
  evidence/                         frozen scenarios, method, raw results
```

Each pack is a self-contained plugin folder. Each skill is one folder with a `SKILL.md` file. A skill may carry `references/` for detail that loads on demand and `scripts/` for code the skill runs. Nothing outside a pack folder is needed to use that pack, except the shared scripts named below.

## The 7 packs and 44 skills

| Pack | Skills | Count | Job |
| --- | --- | --- | --- |
| product | start-here, propose, competitor-analysis, market-segments, beachhead-segment, value-curve, value-proposition, growth-loops | 8 | Decide what to build, on evidence |
| ai-shipping | ship-check, code-review, independent-review, intended-vs-implemented, shipping-artifacts, release-gate, test-harness, document-app, derive-tests, static-audit | 10 | Ship work a fresh reviewer has checked |
| agent-teams | delegation | 1 | Use other agents as peer, builder or reviewer |
| agent-harness | handover, retro, agent-instructions, guardrail-hooks, flight-deck, windows-agent-shell | 6 | Keep the agent setup reliable, owner in the loop |
| app-stack | app-lifecycle, saas-authorization, database-production, auth-production, environments, ui-design, transactional-email, legal-pages, product-analytics, uptime-monitoring, mcp-server, embedded-agents | 12 | Run a web app for real users, provider-neutral |
| product-writing | product-writing | 1 | Briefs, decision records, release notes, updates, replies |
| pm-core | discovery, prioritisation, metrics, experiments, roadmap, go-to-market | 6 | Product management core |
| Total |  | 44 |  |

Pack notes:

- product: research before questions. Every claim is marked by kind: observed fact with source and date, owner call, inference, or unsupported assumption. One proposal artifact holds the research, a jobs map, clickable key journeys on labelled sample data, and open decisions each with a recommendation. The weakest assumption that would change the recommendation is named.
- ai-shipping: a fresh reviewer that never saw the build checks the work, round after round, until nothing new is above low severity and nothing high or critical remains. Only a wording, label or link change may skip a round, and only with the owner agreeing. Release is a go or no-go the owner signs, with evidence for every precondition, then promotion and proof the reviewed build is serving.
- agent-teams: the brief, what never delegates, and a second agent family as peer, builder or reviewer. One session coordinates, another builds, a third reviews. No session reviews its own work.
- agent-harness: a status board that survives context compaction, hard rules turned into hooks, a token budget for the instructions every session reads, and the Windows traps that break agents.
- app-stack: provider-neutral by default, with a hosted profile and a self-hosted profile (Docker on a single server) as starting points. Legal pages are drafted from what the code collects and sends, approved by the owner, and labelled as drafts, not legal advice. Analytics read back what people did, without cookies. Secrets never go in chat. Production keys never sit where development runs can read them. The owner pauses the flow for one-time codes, payments and steps that cannot be undone.
- product-writing: writes from a fact ledger and checks the draft against the source before it ships. Nothing invented, no commitment strengthened, no caveat dropped. Voice and style come from the user's own sample and style guide, with profiles the user sets.

## The 4 manual skills

Four skills start only when the owner starts them. The other 40 start on their own when the work matches.

| Skill | Pack | Why manual |
| --- | --- | --- |
| start-here | product | The entry point. The owner says where things stand, or that they do not know. |
| ship-check | ai-shipping | The full pre-release check. Shipping is an owner decision, never a side effect. |
| handover | agent-harness | Ends a session on purpose, with state and the exact next step. |
| retro | agent-harness | Turns one session's lessons into setup changes, on purpose. |

Manual skills carry `disable-model-invocation: true` in frontmatter where the host agent supports it, and their descriptions say manual only in plain words, so agents without that flag still respect the rule.

## Trigger rules

- A description states the job, when to use the skill, and what it is not for. The "not for" line is what stops two skills fighting for the same work.
- One skill owns one job. Where two skills could match, the narrower job wins, and each description names the neighbour it hands off to.
- A skill's full text loads only when it runs. Only the name and description of every installed skill are carried in every session.
- Skills never trigger on their own for one-way doors: shipping, releasing, paying, deleting, or writing to production. Those steps need the owner.
- The trigger-collision check (below) flags two installed skills claiming the same work, so a user with a strong existing setup can install pack by pack and see clashes before they bite.

## Token budget: method and cap

The always-carried cost is the sum of every installed skill's name and description, because that is what every session reads before any work starts.

Method:

1. The token-cost script reads every `SKILL.md` frontmatter in the collection.
2. It counts name plus description with a documented approximation: characters divided by 4, rounded up per skill, stated as an estimate wherever the number appears.
3. It reports the total, the per-pack totals, and the three longest descriptions.
4. The same script measures any installed set, so users can price their own combination of packs.

Cap: the full 44-skill collection stays at or below 2,350 estimated tokens of always-carried description. A change that breaks the cap fails validation. Descriptions get cut, not the cap raised, unless a release note says why the cap moved. Installing fewer packs costs less, in proportion.

## Scripts

All scripts are fresh code. No keys. Nothing runs unless the agent or the user runs it. Every script has unit tests, a fixture with known defects that must be caught, and a clean fixture that must pass untouched.

Script language follows the job. The full per-file record is `docs/PARITY.md`.

| Language | Count in this tree | Why |
| --- | ---: | --- |
| Python 3.9 or later, standard library | 16 files in `tools/` | Collection tooling that must run the same on Windows, macOS and Linux. That is why there are no shell or PowerShell scripts. |
| Node ESM (.mjs) | 5 | Embedded-agent setup and MCP discovery, inside the user Node app and its SDKs. No build step. |
| CommonJS (.cjs) | 2 | The owner page test and the proof-build check. Plain require, no package type setup in the user repo. |
| TypeScript (.ts and .tsx) | 26 | Templates the user copies into their own TypeScript app. Target app code, not collection tooling. |
| Single-file HTML | 2 | The flight-deck owner page. No build step, opens anywhere, works offline. |
| YAML agent files | 4 | One per manual skill. The host reads that format. |
| JSON manifests | 10 | Marketplace, pack manifests and example config. The host reads that format. |
| GitHub Actions workflow | 1 | Tests only. No deploy workflow, ever. |

| Script | Job |
| --- | --- |
| review wrapper | Starts a fresh reviewer in a second agent family, passes the brief, collects the verdict in a fixed shape. Fails loudly when no reviewer can run. Never silently skips the check. |
| delegation wrapper | Starts a builder or peer session from a cold-start brief and collects its report in a fixed shape. |
| guardrail hooks | Block one-way doors: destructive commands, production writes, deploys without a cleared gate, acting under the wrong identity. Fail closed. |
| newcomer pass | Shows one screen per turn to a blind reader, saves predictions and closing answers, tiles screenshots for judging. |
| contrast checker | Checks text and background colour pairs against contrast thresholds. |
| MCP package checker | Checks an MCP server package shape before it is published or installed. |
| instruction budget checker | Counts the tokens in the instructions every session reads, against the budget. |
| instruction reachability checker | Flags rules in instruction files that no path can reach, and duplicate rules that drift. |
| Windows shell probes | Probe quoting, paths, line endings, encoding and argument passing before a command is trusted. |
| collection validator | Validates every skill folder, frontmatter and pack manifest against this spec. |
| source checker | Proves every cited source still resolves. |
| token-cost report | Measures the always-carried description cost, per the method above. |
| doctor | Checks an install end to end: packs present, manifests valid, scripts runnable, a reviewer family available. |
| trigger-collision check | Flags two installed skills claiming the same work. |

Tests run in GitHub Actions on every pull request. There is no deploy workflow, ever. GitHub holds code and releases. Nothing is deployed to it.

## Install shapes

Four shapes, all from the same folders. Detail and commands are in `docs/INSTALL.md`.

1. Claude Code marketplace: add the marketplace once, install packs at project, local or user scope, turn on auto-update by hand if wanted.
2. Codex plugins: add the marketplace with the Codex plugin command and install packs. The per-pack Codex manifest shape is to be verified in the clean-install test before release, and this spec does not claim a shape that has not been proven on a clean machine.
3. Skills CLI: install skill folders into Cursor, Gemini CLI, OpenCode, Copilot, Windsurf and other agents that read SKILL.md folders.
4. Copy by hand: copy the skill folders into the agent's skills directory. No tooling needed. This shape must always work, on any operating system.

A GitHub Release carries one zip per pack plus a full-collection zip, so anyone can download, fork and install without a marketplace account.

## Versioning

- The collection uses semantic versioning: MAJOR.MINOR.PATCH.
- MAJOR: a skill removed or renamed, a manual skill becoming automatic, or a config change that breaks an existing setup.
- MINOR: a new skill or pack, or a new capability in a skill that keeps old behaviour working.
- PATCH: fixes, wording, and description trims that keep triggers the same or narrower.
- Each pack carries the collection version in its manifest, so an installed set can be read at a glance. The doctor reports mixed versions instead of guessing.
- Every release has notes that say what changed, what to check after updating, and any trigger that got wider.

## What v1.1 adds

V1 covers decide, build, review and release. The name promises product management, so v1.1 adds a product management core pack, planned now and built after v1 proves itself:

- discovery: interview plans, evidence logs, and what would change the decision.
- prioritisation: scoring options against cost, reach and risk, with the trade-off stated.
- metrics: choosing the few numbers that show health, and reading them without fooling yourself.
- experiments: hypothesis, smallest test, guardrail metrics, and a decision rule set before the run.
- roadmap: now, next and later, tied to outcomes instead of dates nobody believes.
- go-to-market: first audience, channel tests, pricing checks, and launch readiness.

V1.1 also carries any fix the evidence run shows v1 needs. Nothing in v1.1 removes a v1 skill without a MAJOR version and a migration note.

## Acceptance bar

- All 44 skills load in Claude Code and Codex from the marketplace, and by copied folder in one other agent. The doctor passes on a clean install.
- Fresh-user proof: a fresh user, on a different agent, a different operating system and a different stack from the maintainer's, installs from the release and completes the start-here flow on their own product, with no maintainer-specific name, rule, default or dead end. A grep for owner, company, product and assistant names on the shipping surface returns only the allowed owner spots.
- Script tests green in GitHub Actions. Seeded-defect fixtures all caught. Clean fixtures pass untouched.
- Always-carried description cost measured and at or below the cap.
- The frozen scenario evidence in `evidence/SCENARIOS.md` is run and published in full, wins and losses.
- One real proof build, labelled as our own example. No invented users, no invented testimonials.
