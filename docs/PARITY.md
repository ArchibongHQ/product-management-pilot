# Language parity record

Date: 18 December 2026, WAT. Version 0.1.0. Fresh code throughout.
Examples are generic. The owner spots for the full repo live in the
LICENSE, the README maintainer line, the pack manifests, the marketplace
manifest, and the documents Owner fields.

Script languages follow the job, not a house preference. Each language
below is kept for the reason stated. A language change needs a written
reason in this file and a test proving the replacement runs everywhere
the first version ran.

## Counts: checked map against this slice

| Language | Checked map | This slice | Note |
| --- | ---: | ---: | --- |
| Python | 25 in the checked map | 16 in this tree | Consolidated: shared tools in `tools/` cover the same jobs with fewer files. Python 3.9 or later, standard library. See the note below the table. |
| Node ESM (.mjs) | 5 | 5 | Exact match. |
| CommonJS (.cjs) | 1 | 1 | Exact match. |
| TypeScript (.ts and .tsx) | 26 | 26 | Exact match, including 2 type shim files and 3 test files. |
| Single file HTML | 1 | 1 | Exact match. |
| YAML agent files | 4 manual skills | 4 | One per manual skill. |
| JSON manifests | marketplace and packs | 10 | One marketplace manifest, 6 pack manifests, example config, hook settings, and the evidence results template. |
| GitHub Actions workflow | 1 tests workflow | 1 | Tests only. No deploy workflow. |
| Shell, PowerShell, batch | 0 | 0 | None introduced. Python covers cross platform tooling. |

Python count note: the checked map had 25 Python files because several
skills carried their own copy of shared tooling. This tree keeps one
shared `tools/` folder with 16 Python files, tests included. The jobs
are the same. The language, runtime floor and dependency posture are
the same. Only the file count changed, and the reason is written here.

## Why each language

- Python for collection tooling: one script runs on Windows, macOS, and
  Linux. That is why the checked map has no shell or PowerShell scripts.
- Node ESM (.mjs) for embedded agent setup and MCP discovery: that work
  lives inside the user Node application and its SDKs. No build step.
- CommonJS (.cjs) for the owner page test: plain require runs with no
  package type setup in the user repo.
- TypeScript for embedded agent templates: the user copies them into their
  own TypeScript app. It is target app code, not collection tooling.
- Single file HTML for the flight deck owner page: no build step, opens
  anywhere, works offline.
- YAML for manual skill agent files and JSON for manifests: the hosts read
  those formats, so the format is the contract.

## Per file record

| File | Language | Runtime floor | Dependencies | Entry point | Why this language | Deviation |
| --- | --- | --- | --- | --- | --- | --- |
| `app-stack/skills/embedded-agents/templates/agent-card.tsx` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/agent-runner.test.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | test file, run by user test runner | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/agent-runner.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/audit-log.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/config.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/confirmation-dialog.tsx` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/confirmation.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/cost-cap.test.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | test file, run by user test runner | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/cost-cap.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/errors.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/example-tools.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/index.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/jsx.d.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | type shim, deleted once app types cover it | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/message-list.tsx` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/provider.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/rate-limit.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/react-shim.d.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | type shim, deleted once app types cover it | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/redact.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/route.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/session-store.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/system-prompt.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/tool-call-view.tsx` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/tool-registry.test.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | test file, run by user test runner | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/tool-registry.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/types.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/templates/use-agent.ts` | TypeScript | TypeScript 5, ES2022, DOM lib for route and client files | none | copied file, imported by user app | Copied into the user TypeScript app. Target app code, not collection tooling. | none |
| `app-stack/skills/embedded-agents/scripts/setup.mjs` | Node ESM (.mjs) | Node 18 or later | none, standard library only | `node setup.mjs [--write]` | Lives in the user Node app. Setup checks Node and prints steps. | none |
| `app-stack/skills/embedded-agents/scripts/check-env.mjs` | Node ESM (.mjs) | Node 18 or later | none, standard library only | `node check-env.mjs [--require NAME]` | Lives in the user Node app. Checks server env names, never values. | none |
| `app-stack/skills/mcp-server/scripts/discover-mcp.mjs` | Node ESM (.mjs) | Node 18 or later | none, standard library only | `node discover-mcp.mjs --config FILE` | MCP config sits in the Node ecosystem. Reads local JSON, offline by default. | none |
| `app-stack/skills/mcp-server/scripts/probe-mcp.mjs` | Node ESM (.mjs) | Node 18 or later | none, standard library only | `node probe-mcp.mjs --url URL --allow-network` | MCP over HTTP from Node. Network only with an explicit flag. | none |
| `app-stack/skills/mcp-server/scripts/validate-tools.mjs` | Node ESM (.mjs) | Node 18 or later | none, standard library only | `node validate-tools.mjs --file FILE` | Tool lists are JSON in the Node ecosystem. Offline shape check. | none |
| `agent-harness/skills/flight-deck/owner-page.html` | Single file HTML | Any modern browser, no build | none | open the file | Owner page must open anywhere with no build step. | none |
| `agent-harness/skills/flight-deck/tools/test_owner_page.cjs` | CommonJS (.cjs) | Node 18 or later | none, plain require | `node tools/test_owner_page.cjs` | Plain require runs with no package type setup in the user repo. | none |
| `agent-harness/skills/handover/agents/openai.yaml` | YAML | host that reads agents/openai.yaml | none | host reads the file | Manual skill agent file. Host format decides the language. | shape verified 18 Dec 2026, see below |
| `agent-harness/skills/retro/agents/openai.yaml` | YAML | host that reads agents/openai.yaml | none | host reads the file | Manual skill agent file. Host format decides the language. | shape verified 18 Dec 2026, see below |
| `ai-shipping/skills/ship-check/agents/openai.yaml` | YAML | host that reads agents/openai.yaml | none | host reads the file | Manual skill agent file. Host format decides the language. | shape verified 18 Dec 2026, see below |
| `product/skills/start-here/agents/openai.yaml` | YAML | host that reads agents/openai.yaml | none | host reads the file | Manual skill agent file. Host format decides the language. | shape verified 18 Dec 2026, see below |

## Deviations and assumptions

1. YAML and Codex manifest shapes verified 18 December 2026 against
   the official Codex documentation (Build plugins and Agent Skills,
   developers.openai.com/codex). The manual skill files use an
   `interface` block with `display_name`, `short_description`, and
   `default_prompt`, plus `policy.allow_implicit_invocation: false`,
   which the docs define as explicit invocation only. Each pack also
   carries `.codex-plugin/plugin.json` (name, version, description,
   author, interface display name, skills path) and the repo carries
   `.agents/plugins/marketplace.json` with one entry per pack, each
   source path relative to the marketplace root. The validator checks
   the Codex manifest name, required fields and skills path. What is
   not proven: a live Codex install on a clean machine. That stays
   with the fresh-user proof, and the install guide says so.
2. TypeScript templates import nothing outside the template folder.
   Two shim files, `jsx.d.ts` and `react-shim.d.ts`, stand in for React
   and JSX types so the set typechecks alone. The user deletes both once
   their app types cover them. This keeps the no dependency posture.
3. The route template uses standard Request and Response objects instead
   of one framework type. A framework wrapper is a few lines. This is a
   provider neutral choice inside the same language, not a language
   deviation.
4. Node floor is set at 18 for the .mjs and .cjs files. The checked map
   did not state a Node floor for this slice. Node 18 gives global fetch
   and AbortSignal.timeout, which the probe script needs. No build step
   and no dependencies, same posture as the map.
5. No language change was made, so no equivalence test is owed. If a
   future change moves a script to another language, record the reason
   here and add a test proving it runs everywhere the old one ran.

## Security notes for this slice

- Secrets stay server side. The client hook and card never see a key.
- Irreversible tools stop for confirmation of that exact call.
- Audit records redact key shaped fields before the sink writes them.
- Cost cap and step cap bound every run. Rate limit template included.
- MCP scripts are offline by default. Network needs an explicit flag.
  Config secrets are never printed. Env check prints names, never values.
- Owner page renders board data with textContent only, makes no network
  calls, and stores nothing.

## How the user adapts the templates

See `app-stack/skills/embedded-agents/templates/README.md`. Short form:
implement the provider, session store, and audit sink adapters, register
tools, set the cost cap, wire the route, restyle the card and dialog.

## Verification run for this slice

Run on Node 24.22.1, serially, 18 December 2026 WAT.

- `node --check` passed for all 5 .mjs files and the 1 .cjs file.
- Owner page test passed: 7 checks, exit 0.
- Setup script exit 0. Env check exit 0 when set, exit 1 when missing,
  values never printed.
- MCP discover listed 2 servers from a fixture config, offline, and did
  not print the fixture secret. Tool validation exit 0 on a valid file
  and exit 1 with 3 named problems on an invalid file.
- Probe script without the network flag exit 2 and made no network call.
- YAML files parsed. Manual invocation flag read back as false.
- TypeScript was not typechecked. No tsc is on the path here and no
  install was made for this slice. Imports were checked by grep: local
  files only, plus react, which the shim file covers. Run tsc in the
  target app, or in CI once the repo toolchain lands, before release.
  Direct Node execution of the template tests stops at extensionless
  import resolution, which is normal for bundler based TypeScript apps.
- Banned dash scan over all 39 files in this slice: em dash 0, en dash 0.
  Forbidden name scan over the same files: no hits.

Proof-build note: `examples/proof-build/` adds one HTML file and one
.cjs check. Those are example files, not parity files, and they are
counted in `docs/SPEC.md`, not in the table above.
