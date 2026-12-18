# Fresh-user proof, 18 December 2026

Method: a fresh session simulated a new user working only from
the published v0.1.5 release zip, downloaded from the release page
and extracted clean. Persona: owner of a small physiotherapy
practice in Toronto, Canada, prices in Canadian dollars, no coding
background, an agent that reads SKILL.md folders in the Codex
shape. Idea: patients miss follow-up appointments, is a reminder
and rebooking tool for small clinics worth building. No maintainer
setup, no installed skills, no web research.

What held up with no dead end:

- All 6 packs carry `.codex-plugin/plugin.json`, complete and
  matching the install guide claim. Root marketplace lists all 6.
- The 4 manual skills carry `agents/openai.yaml` with implicit
  invocation off. No other skill does.
- Copied-folder validator PASS. Doctor exit 0 on the extracted
  tree and on the copied install.
- Start-here classified the idea, stated unknowns honestly, and
  ended in one decision: do not build or buy yet, commission one
  research-backed proposal, decide build, buy, fix the current
  process, or drop it.

Dead ends and misfits found, all fixed in v0.1.6:

1. Install guide never said to unzip, where the extracted folder
   belongs, or to ignore maintainer files in the zip root. Fixed.
2. Role list excluded a practice owner. Fixed.
3. Idea-stage users were told to install code-shipping skills.
   Guide now says product pack alone first. Fixed.
4. Copy-by-hand promised no tooling, then required a terminal
   Python command with no agent-runs-it line and no Windows note.
   Fixed in the guide.
5. No project-folder step for a user with no repo, and the Codex
   copy destination was never stated plainly. Fixed.
6. Doctor warned about missing Python scripts in a copied install
   that legitimately has none, and reviewer warnings read as
   failure. Doctor fixed, guide explains both warnings.
7. Start-here agent file promised research and screens the skill
   itself forbids. Fixed to a routing prompt.
8. Start-here never carried country, currency or regulated-data
   constraints into the next step, and thin-idea versus rival-hinge
   routing had no tie-breaker. Both fixed in the skill.

Honest limits: simulated fresh user on Linux with Python present.
A live Codex marketplace install on a clean machine, a different
operating system, and a real non-coder at a terminal remain
unproven. The install guide states the live Codex limit plainly.

## Second run, 18 December 2026: two more personas, plus live Codex

Method: simulated fresh users, labelled simulated, working only from
the published v0.2.0 full-collection zip, downloaded from the release
page and extracted clean per persona. No maintainer setup. Each
persona followed the install guide by the copy-by-hand path to a
first decision through start-here.

Persona A: school administrator in Nairobi, Kenya, prices and fees
in Kenyan shillings, no coding background, hosted profile when
building starts. Idea: parents miss school fee deadlines, and she
wants to know if a reminder tool is worth it. She copied the 8
product pack skill folders into a new project folder. The copied
validator passed, the copied doctor exited 0 with one reviewer
warning the guide already explains, and start-here classified the
idea as thin evidence and routed it to propose first, carrying the
country, currency and parent contact details as context for the
next step. First decision: commission the proposal, do not build
yet, and pick the hosted profile only if the proposal is approved.

Persona B: freelance designer in Sao Paulo, Brazil, income in
Brazilian reais, some coding, self-hosted profile on one server he
runs. Idea: a small tool for client portfolio reviews. He copied
the product, ai-shipping and app-stack skill folders, 30 skills.
The copied validator passed, the copied doctor exited 0 with the
same explained warning, and the self-hosted profile file was
present inside the copied app-stack skills. Start-here routed the
idea to propose before any server work. First decision: prove a
client wants it, then build self-hosted.

Dead ends found in this run, all fixed in the install guide unless
named otherwise:

1. The Codex marketplace in the published v0.2.0 release listed no
   packs. Cause: each marketplace entry was missing the required
   local source field. Fixed in the repo marketplace file, with a
   seeded test so it cannot regress quietly, and the guide now
   states the limit until the next release. See the live proof
   below.
2. The guide never gave the exact Codex install command. It now
   does, per pack.
3. The Claude Code pack list and the trigger-collision command both
   missed the pm-core pack. Both now include it. The collision
   check then covers all 44 skills and passes.
4. The role list did not include an administrator. It does now.
5. Neither persona could find where the hosted or self-hosted
   profile lives, or when to pick one. The guide now says the
   profiles live in the app-stack pack, inside each skill, and the
   pick happens when building starts, not at the idea stage.
6. Copy-by-hand never spelled out the pack folder shape. It now
   says each pack holds a skills folder and gives the product pack
   as the example.
7. The skills CLI path never stated it needs Node.js. It does now.
8. The doctor section led with the whole-collection check, which
   checks packs a copy-by-hand user may not have installed. It now
   points copied installs at the copied form first.

Live Codex proof, same date: codex-cli 0.164.0-alpha.9, clean
isolated home, marketplace added from a local copy of this repo.
Before the marketplace fix, the marketplace added but listed no
plugins. After the fix, it listed all 7 packs, all 7 installed and
enabled at version 0.2.0, 44 skills landed in the plugin cache,
and the 4 manual skills kept implicit invocation off in their
installed agent files. No signed-in session was run, so manual
behaviour is proven from the installed files, not from watching a
session refuse to auto-start a skill.

User-agnostic audit, same date: personas and scenarios stay generic
across role, country, currency and stack. A name search across the
repo returns the owner only in the allowed owner spots, plus the
repository slug inside install commands, which is the address users
install from. No company name and no assistant name appear. No
internal build rule is imposed on users in the guide or this proof.

Honest limits: both personas are simulated, on a Linux host, by an
agent following the guide. A real non-coder at a terminal, other
operating systems in person, and a signed-in Codex session remain
unproven. The CI matrix now covers the tools on Windows and macOS
with Python 3.9 and 3.12, but that proves the tools run there, not
that a fresh user succeeds there. The published v0.2.0 Codex path
stays broken for users until a release carries the marketplace fix.

## CI fresh-install proof, 18 December 2026

Method: a new `fresh-install` job in `.github/workflows/tests.yml`
runs on Windows, macOS and Ubuntu runners. It downloads the latest
published full-collection release zip, unzips it to a clean folder
outside the checkout, and runs `tools/fresh_install_check.py`. The
checker follows the copy-by-hand route in `docs/INSTALL.md`
literally, as a script: it makes a new project folder, copies every
skill folder from each pack's `skills/` folder into the project's
`.agents/skills/` directory, then runs the collection's own doctor
and validator on that copied install with `--copied`. It asserts
44 skill folders landed, each with `SKILL.md`; exactly the 4 manual
skills carry `disable-model-invocation`; the guide and start-here
carry a first step a non-coder can follow, including carrying
country and currency context into the next step; and a scan of the
installed skills plus the collection surface finds no maintainer,
company or assistant name outside the allowed owner spots and no
absolute path from a build machine. The scan excludes `evidence/`
and `examples/`, the maintainer files the guide tells users to
ignore. The persona in the script is generic: any role, industry,
country, currency, agent, operating system and stack, because the
steps assume none of them. Seeded tests prove the checker itself:
a clean fixture passes, and a missing skill, a forbidden name and
an absolute build path each fail.

What this proves: the published zip a fresh user downloads
installs by the documented route and passes the documented checks
on Windows, macOS and Ubuntu, with no maintainer name or build
machine path in what lands. One honest detail: on a clean runner
the doctor ends `SUMMARY WARN` with 0 failures, because no
reviewer tool is installed there. The guide already calls that
warning harmless, and the checker prints the exact verdict rather
than rounding it up to PASS. The validator ends PASS.

What this does not prove: simulated and CI proof is not in-person
proof. No script can see where a real non-coder hesitates, which
sentence they misread, or what their agent does with the folders.
The remaining human step is exact: one real person on Windows or
macOS installs from the release following `docs/INSTALL.md`, runs
start-here on their own idea, and reports where they got stuck.
Until that report exists, fresh-user success on another operating
system in person stays unproven, and the issue tracking it stays
open.
