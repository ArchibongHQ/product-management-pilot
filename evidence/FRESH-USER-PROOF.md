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
