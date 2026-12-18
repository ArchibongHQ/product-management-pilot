# Install Product Management Pilot

Pick the path for your agent. Every path installs the same 7 packs and 44 skills. You can install one pack or all seven. Start with `product` and `ai-shipping` if you are not sure. If you only have an idea and no code yet, install `product` alone first.

Whoever you are, this works the same: any product manager, founder, designer, administrator, team lead, or owner of a small business or practice, any industry, country, currency and team size, on Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Copilot, Windsurf, or any agent that reads SKILL.md folders, on any operating system and any stack. The hosted and self-hosted profiles in the app-stack pack are starting points, not a required stack. You pick a profile when you start building, not at the idea stage: add the app-stack pack then, and each of its skills carries both profiles in its own `references/` folder (`hosted-profile.md` for managed services, `self-hosted-profile.md` for one server you run). Pick one profile per app, or mix by role. You bring your own accounts and keys, and you enter keys where a skill says, never in chat. Nothing phones home. There is no telemetry and no account with us. Config lives in your own repository, and every default is documented and changeable.

## One-prompt install

Paste this into your coding agent and let it do the steps for your setup:

```text
Install Product Management Pilot from ArchibongHQ/product-management-pilot.
Detect which agent you are and use the matching path in docs/INSTALL.md.
Install the product and ai-shipping packs first, at project scope unless
I say otherwise. Then run the doctor check and show me the result.
Do not ask me for any key, token or password in chat.
```

If the agent asks about scope, the choices are below. If it cannot run commands, use the copy-by-hand path. No project yet? Make a new folder for the idea, open your agent in that folder, and install there. That folder is your project.

## Claude Code

Add the marketplace once:

```text
/plugin marketplace add ArchibongHQ/product-management-pilot
```

Install packs. Replace `product` with any pack name: `product`, `ai-shipping`, `agent-teams`, `agent-harness`, `app-stack`, `product-writing`, `pm-core`.

```text
/plugin install product@product-management-pilot
```

Scope choices, set at install time or in the plugin manager:

| Scope | Where it lives | Use it when |
| --- | --- | --- |
| project | Shared with the repo, committed for the team | The whole team should get the same skills |
| local | This repo, this machine only | You are trying it on one project |
| user | Every project on this machine | You want it everywhere you work |

Auto-update is off until you turn it on. In the plugin manager, open the marketplace and enable auto-update if you want new versions to arrive on their own. Leave it off if you prefer to read release notes first. Either way, updates never change your config files.

Check what is installed:

```text
/plugin list
```

## Codex

Add the marketplace and install packs:

```bash
codex plugin marketplace add ArchibongHQ/product-management-pilot
codex plugin list
codex plugin add product@product-management-pilot
```

Repeat the last command per pack, replacing `product` with any pack name from the list.

Proven live 18 December 2026 with codex-cli 0.164.0-alpha.9 in a clean, isolated home, from a local copy of this repo: the marketplace listed all 7 packs, all 7 installed and enabled, 44 skills landed in the plugin cache, and the four manual skills kept `policy.allow_implicit_invocation: false` in their installed `agents/openai.yaml`, so Codex runs them only when you name them. One honest limit: the published v0.2.0 marketplace file was missing a required field, so `codex plugin list` showed no packs from that release. That is fixed in this repo and ships in the next release. Until then, add the marketplace from a local clone of this repo, or use the copy-by-hand path below. If your Codex version still does not list the packs, open an issue with your Codex version.

## Skills CLI (Cursor, Gemini CLI, OpenCode, Copilot, Windsurf and others)

If your agent reads SKILL.md folders, install skill folders with the skills CLI. This path needs Node.js, because it runs through `npx`:

```bash
npx skills add ArchibongHQ/product-management-pilot
```

Pick the packs or single skills you want when the CLI asks, and pick the agents to install into. Re-run the same command to add more later. Check your CLI version's help for the exact flags, since they change: the rule that does not change is one folder per skill, with `SKILL.md` inside.

## Copy by hand

This path always works, on any operating system. Copying needs no tooling. The check in step 4 uses Python, and your agent can run it for you.

1. Download a pack zip or the full-collection zip from the GitHub Release, or clone the repo. Unzip it anywhere, for example your Downloads folder. The extracted folder is the collection, not your project. Files named `AGENTS.md`, `evidence/` and `examples/` are for people changing or checking the collection. Ignore them.
2. Make a folder for your idea or product if you do not have one, and open your agent there. Copy the skill folders you want into that project's skills directory (next paragraph). Inside the extracted collection, each pack folder holds a `skills/` folder, and each skill is one folder inside that, with a `SKILL.md` file inside it. For the product pack alone, copy the folders inside `product/skills/`. Copy the whole folder, including any `references/` and `scripts/` inside it.
3. Restart the agent, or start a fresh session, so it reads the new descriptions.
4. Run the doctor check below.

Common skills directories: `.claude/skills/` in a project or `~/.claude/skills/` for Claude Code, `.agents/skills/` in a project for Codex and agents that follow the shared convention. If you are not sure, check your agent's docs for where it reads SKILL.md folders. The folders themselves do not change between agents.

## Your first prompt

| What you have | First prompt |
| --- | --- |
| An idea | `Use start-here. I have an idea: [one or two sentences]. Here is what I know so far: [facts, links, numbers].` |
| An app without docs | `Use start-here. This repo is a working app with no useful docs. Tell me where things stand and what to check before anyone else uses it.` |
| A bug | `Use start-here. Users report this bug: [what happens, what should happen, how to trigger it].` |
| No idea where things stand | `Use start-here. I do not know where this product stands. Read the repo and tell me what is done, what is risky, and what the next step is.` |

Four skills start only when you start them: `start-here`, `ship-check`, `handover` and `retro`. The other 40 start on their own when the work matches. If a skill starts when you did not want it, say so in the session and check the trigger-collision report below.

## Doctor check

After installing, run the doctor, or ask your agent to run it and show you the result. If you copied skill folders by hand, use the `--copied` form further down this section instead of the first command below, because that form checks the folders you actually installed. The `tools/` folder sits in the extracted collection folder, so run the command from inside that folder, or give the full path to `tools/doctor.py`. It checks that packs are present, manifests are valid, scripts run, versions match, and a reviewer agent family is available for fresh-agent review. A reviewer family is a second agent that can review work fresh. If the doctor warns that some reviewer tools are missing but the agent you use was found, you can ignore that warning. On Windows the Python command is often `python`, not `python3`.

```bash
python3 tools/doctor.py .
```

Run it from the repo root, or point it at your install folder:

```bash
python3 tools/doctor.py /path/to/your/install
```

A clean result prints one line per check and ends with a `SUMMARY` line: PASS, or WARN when only a reviewer tool is missing or a copied pack holds no Python scripts. Both warnings are harmless. Any failure names the pack or file that failed. If you already run other skills, also run the trigger-collision check. It flags two installed skills claiming the same work, so you can keep the one you trust and drop the other:

```bash
python3 tools/trigger_collisions.py product ai-shipping agent-teams agent-harness app-stack product-writing pm-core
```

Copied the skill folders by hand instead of installing packs? Point the
same tools at the folder that holds `skills/` and add `--copied`. A
copied install has no pack manifest, and the flag says so instead of
failing you for it:

```text
python3 tools/validate.py /path/to/.agents --copied
python3 tools/doctor.py /path/to/.agents --copied
```

Scripts need Python 3.9 or later for the collection tools in `tools/`. They use the standard library, need no keys, and run only when you or your agent runs them. Two parts need Node: the embedded-agents setup and MCP discovery scripts (.mjs), which run inside your own Node app, and the owner page test (.cjs). The embedded-agents templates are TypeScript you copy into your own app. The flight-deck owner page is one HTML file that opens anywhere. Why each language is used is recorded in `docs/PARITY.md`. There are no shell or PowerShell scripts to run.

## Update

- Claude Code: with auto-update on, new versions arrive on their own. With it off, open the plugin manager and update the marketplace, then the packs.
- Codex: re-run the marketplace add command, then update the installed packs from the plugin list.
- Skills CLI: re-run the add command. It refreshes the folders it installed.
- Copy by hand: download the new release zip and replace the skill folders. Your config files live in your repo, outside the skill folders, so replacing folders does not touch them.

Read the release notes before a MAJOR update. They say what changed, what to check, and any trigger that got wider.

## Uninstall

- Claude Code: `/plugin uninstall product@product-management-pilot`, once per pack, then remove the marketplace if you want it gone.
- Codex: remove the packs from the plugin list, then remove the marketplace.
- Skills CLI: remove the skill folders the CLI installed, or use its remove command if your version has one.
- Copy by hand: delete the skill folders you copied.

Uninstalling removes skills only. Your product, your config and anything the skills wrote into your repo stay where they are. Delete those yourself if you want them gone.
