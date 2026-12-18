# AGENTS.md: Product Management Pilot

Owner: Peter Archibong (ArchibongHQ)

How to operate in this repo. Keep this file under 200 lines. Detail
lives in `docs/SPEC.md`, the skills and the evidence folder.

## Project overview

An agent skill collection: 44 skills in 7 packs, plus scripts. It
helps product managers and founders who ship with coding agents
decide what to build, build it, have a fresh agent review it, and
release it to paying users. Public repo, MIT licence.

## User-agnostic, always

- Any product manager, founder or designer, any industry, country,
  currency and team size. No knowledge of the maintainer, the
  maintainer's companies, products or setup may be needed.
- Agent-agnostic: Claude Code, Codex, Cursor, Gemini CLI, OpenCode,
  Copilot, Windsurf, or any agent that reads SKILL.md folders. No
  assistant name assumed. Reviewer and builder families are detected
  or set by the user.
- Stack-agnostic: hosted and self-hosted profiles are starting
  points, not a required stack. Stack skills state the job, checks
  and traps first, then provider steps as replaceable adapters.
  Users bring their own accounts and keys, entered where the skill
  says, never in chat.
- Internal build rules govern the prose shipped in this repo. They
  never become product behaviour. Product-writing follows the
  user's voice and style guide, with profiles the user sets.
- Examples, fixtures and scenarios are generic and varied. Nothing
  assumes one country, a solo founder, a SaaS product, or a coding
  background without offering the other path.
- Config lives in the user's own repo. Defaults documented and
  changeable. No telemetry, no phone-home, no account with us.
  Offline except research or a provider the user chose.

## Layout

```text
.claude-plugin/marketplace.json   marketplace listing the 7 packs
product/ ai-shipping/ agent-teams/
agent-harness/ app-stack/ product-writing/
  .claude-plugin/plugin.json      pack manifest
  skills/<name>/SKILL.md         one folder per skill
tools/                            checkers, wrappers, hooks, doctor, tests
docs/                             SPEC.md, INSTALL.md, PARITY.md
examples/proof-build/             labelled local example, not live
evidence/                         frozen scenarios and results
```

## Key commands

- Validate the collection: `python3 tools/validate.py . --ban-dashes`
- Doctor an install: `python3 tools/doctor.py .`
- Trigger collisions: `python3 tools/trigger_collisions.py product ai-shipping agent-teams agent-harness app-stack product-writing`
- Token-cost report: `python3 tools/token_cost.py .`
- Run tests: `python3 -m unittest discover -s tools/tests`
- Node syntax checks: `node --check` on every `.mjs` and `.cjs` file
- Owner page test: `node agent-harness/skills/flight-deck/tools/test_owner_page.cjs`
- Proof-build check: `node examples/proof-build/test_waitlist.cjs`
- Prose scan: grep the shipping surface for banned dash characters.
  The count must be zero before anything ships. Name the scope.

Scripts need Python 3.9 or later for collection tooling, Node for
the .mjs scripts inside a user Node app and the .cjs tests, and a
TypeScript app for the copied templates. No shell or PowerShell
scripts. No keys. Nothing runs unless the agent or user runs it.
The language record is `docs/PARITY.md`.

## Skill rules

- One skill, one job, one folder. The description states the job,
  when to use it, and what it is not for.
- Four manual skills only: start-here, ship-check, handover, retro.
  They carry `disable-model-invocation: true` and say manual only
  in plain words. The other 40 may start on their own.
- Always-carried description cost stays at or below the cap in
  `docs/SPEC.md`. Cut descriptions, never raise the cap silently.
- A skill's full text loads only when it runs. Detail goes in
  `references/`, loaded on demand.
- Every script ships with tests: a seeded-defect fixture that must
  be caught and a clean fixture that must pass untouched.
- Frozen evidence scenarios do not change after the first scored
  run. A change is a new version and a new run, both kept.

## Workflow: branches, commits, PRs

- Never commit directly to `main`. Every change gets a branch off
  `main`: `feat/`, `fix/`, `docs/` or `refactor/`.
- Small atomic commits, one logical unit each, Conventional Commits
  form. Commits are signed. Git identity matches the GitHub account.
- PR against `main` with a summary of what and why, plus `Closes #n`
  where an issue exists. Update the README as you go.
- Tests run in GitHub Actions on every PR. Merge only on green.
- Releases carry one zip per pack plus a full-collection zip.
  A release is distribution. It is never deployment.

## Do not do

- Never reference any source collection, and never credit one, in
  anything that ships. All text, examples and code are fresh.
- Never reference another project: no examples, components, rules
  or mentions derived from other work. Each build stands alone.
- Never use an internal agent name in anything pushed: docs, code,
  comments, fixtures, help text or descriptions. Agent-neutral
  wording only.
- Never name the maintainer or any company except the owner, named
  in full in the allowed owner spots only: LICENSE, README
  maintainer line, marketplace owner, plugin author fields,
  this file's owner line.
- Never deploy to GitHub. No Pages, no deploy workflow, ever.
  GitHub holds code and releases only.
- Never put a credential, token, password or cookie in chat, a
  file, a log or code. Credentials live in the secure vault or
  connector flow only. Skills tell users the same.
- OTP pause: on any sign-in page asking for a one-time code, pause
  and ask the owner to provide it. Never enter, resend or hunt for
  codes first. Use the owner's code on that page only.
- Never invent users, testimonials, case studies or proof. Real
  proof needs a permission record. The proof build is labelled as
  our own example.
- Never weaken a test, gate or scan to get green. Fix the cause.
- Never claim a result that was not run. Recorded, built, merged,
  live, delivered and proven are different states. Name the state.

## Verification

Before anything is called done:

1. Validator passes. Doctor passes on a clean install.
2. Full test suite green, seeded defects caught, clean fixtures
   untouched. No affected-tests-only proof presented as full.
3. All 44 skills load in Claude Code and Codex from the marketplace,
   and by copied folder in one other agent.
4. Fresh-user proof: a fresh user on a different agent, operating
   system and stack installs from the release and completes the
   start-here flow with no maintainer-specific name, rule, default
   or dead end. A grep for owner, company, product and assistant
   names returns only the allowed owner spots.
5. Token-cost report at or below the cap, number recorded.
6. Prose scan zero on the shipping surface, scope named.
7. Evidence results published in full, wins and losses, or the
   honest limit stated in the release notes.
