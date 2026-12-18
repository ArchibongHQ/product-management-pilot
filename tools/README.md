# Tools

Small Python scripts, standard library only, Python 3.9 or later.
Each one has `--help`, plain output, and a documented exit code.
Nothing runs on import. Nothing phones home, and there is no
telemetry. The network is touched only by `check_sources.py
--online`, and only for the urls you list.

These tools work with any agent, operating system and stack. Config
lives in your own repo: copy `config.example.json`, change the
defaults, and pass it with `--config` where a tool accepts one.
Defaults are documented in each tool help text. Style scans are
opt-in. No house style is imposed on your product or writing.

## Collection checks

- `validate.py` checks packs, manifests, skill frontmatter,
  description length, duplicate names, and token estimates.
- `token_cost.py` reports always-carried description tokens per
  pack against a budget.
- `doctor.py` checks an install end to end and reports platform,
  Python version, scripts and reviewer tools found.
- `trigger_collisions.py` flags skills claiming the same work.
- `fresh_install_check.py` installs an extracted release
  collection by the copy-by-hand route into a clean project
  folder and asserts the fresh-user basics: skill count, manual
  skills, first steps, doctor and validator on the copied
  install, and a name and absolute-path scan. Scripted proof,
  not a person.
- `check_sources.py` checks a cited sources list is fresh.
- `check_budgets.py` checks an instruction file budget and that
  its references exist.

## Guards

- `guard_one_way_doors.py` blocks destructive commands.
- `block_wrong_identity.py` blocks the wrong git identity.
- Examples live in the `hooks` folder.

## Build and review helpers

- `review_wrapper.py` runs a fresh reviewer tool you configure and
  captures its verdict. It fails loudly when none is available.
- `newcomer_pass.py` plans and scores one-screen-per-turn passes.
- `contrast.py` reports WCAG contrast ratios.
- `check_mcp_package.py` validates an MCP package manifest shape.
- `check_ship_report.py` checks a ship-check report, or with
  `--writing-package` a sendable document package, against the
  owner question cap: at most three, batched at the end.
- `windows_probe.py` reports Windows shell traps in a command.

## Tests

Run from the repository root:

    python3 -m unittest discover -s tools/tests -v

Tests use seeded defects that must be caught and clean fixtures
that must pass. They call no external reviewer and no network.
