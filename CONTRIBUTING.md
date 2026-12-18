# Contributing

Thanks for helping. Small, atomic changes land fastest.

## Before you start

- One skill owns one job. Check the pack README first, so two skills
  do not claim the same work. Run the trigger collision check.
- Examples stay generic and varied across roles, industries,
  countries and currencies. Nothing may assume one country, one
  stack, one agent or one team size without offering the other path.
- Style is the user's. Skills follow the user's voice and style
  guide, with profiles the user sets. Do not add house rules.

## Making a change

1. Branch from `main`: `feat/`, `fix/`, `docs/` or `refactor/`.
2. Keep commits small, one logical unit each, in Conventional
   Commits form. Sign your commits.
3. A skill description states the job, when to use it, and what it
   is not for. Keep the always-carried token total at or below the
   cap in `docs/SPEC.md`. Cut descriptions, never raise the cap
   silently.
4. Every script change ships with tests: a seeded-defect case that
   must be caught and a clean case that must pass untouched. Never
   weaken a test or a gate to get green. Fix the cause.
5. Update the README, pack README, changelog and docs in the same
   pull request when behaviour changes.

## Checks before a pull request

```bash
python3 -m unittest discover -s tools/tests
python3 tools/validate.py . --ban-dashes
python3 tools/token_cost.py .
python3 tools/doctor.py .
python3 tools/trigger_collisions.py product ai-shipping agent-teams agent-harness app-stack product-writing
```

All five must pass. Open the pull request against `main` with a
summary of what changed and why, plus `Closes #n` where an issue
exists. Merge only on green.
