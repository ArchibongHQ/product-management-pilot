#!/usr/bin/env python3
"""Estimate the always-carried description token cost of a collection.

Method: tokens = round(words x 1.33) per skill description. Manual
skills (disable-model-invocation: true) are listed but not counted,
because an agent does not carry their descriptions every session.
This is an estimate, not a tokenizer count.

Exit codes: 0 within budget, 1 over budget or bad tree, 2 bad usage.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import estimate_tokens, find_packs, is_manual, parse_frontmatter


def report(root):
    """Return (rows, total). Rows are (pack, auto_tokens, manual_tokens, count)."""
    rows, total = [], 0
    for pack in find_packs(Path(root)):
        auto = manual = count = 0
        skills_dir = pack / "skills"
        files = sorted(skills_dir.glob("*/SKILL.md")) if skills_dir.is_dir() else []
        for skill_file in files:
            fields, err = parse_frontmatter(
                skill_file.read_text(encoding="utf-8", errors="replace"))
            if err:
                continue
            tokens = estimate_tokens(fields.get("description", ""))
            count += 1
            if is_manual(fields):
                manual += tokens
            else:
                auto += tokens
        rows.append((pack.name, auto, manual, count))
        total += auto
    return rows, total


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", help="collection root, or one pack folder")
    parser.add_argument("--budget", type=int, default=None,
                        help="token budget for the total (default 2350)")
    parser.add_argument("--config",
                        help="JSON config in the user repo: token_budget")
    args = parser.parse_args(argv)
    if not Path(args.root).is_dir():
        print("ERROR root folder does not exist: %s" % args.root)
        return 1
    budget = args.budget
    if budget is None and args.config:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        budget = int(config.get("token_budget", 2350))
    budget = 2350 if budget is None else budget
    rows, total = report(args.root)
    if not rows:
        print("ERROR no packs found under %s" % args.root)
        return 1
    print("Method: round(words x 1.33) per description, manual skills excluded.")
    for name, auto, manual, count in rows:
        print("%s: %d tokens, %d skill(s), %d manual tokens not carried"
              % (name, auto, count, manual))
    print("TOTAL: %d tokens (budget %d)" % (total, budget))
    if total > budget:
        print("OVER BUDGET by %d tokens" % (total - budget))
        return 1
    print("WITHIN BUDGET")
    return 0


if __name__ == "__main__":
    sys.exit(main())
