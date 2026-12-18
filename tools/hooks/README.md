# Guardrail hook examples

These examples wire two guard scripts into an agent that supports
pre-tool hooks. Adapt the paths to where you installed the tools.
The guards read hook JSON on stdin and exit 2 to block, 0 to allow.

- `guard_one_way_doors.py` blocks destructive commands, force
  pushes to main, destructive database statements, production
  deploys without a gate file, and reading secrets files.
- `block_wrong_identity.py` blocks work when the git name or email
  does not match the identity you configured.

Settings example: `settings.example.json` in this folder. Replace
the example name, email and paths with your own. Config lives in
your repo. Nothing here phones home.

Agents without hooks can still run the same scripts in a pre-commit
hook, a CI step, or by hand before a risky command.
