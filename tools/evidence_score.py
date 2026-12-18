#!/usr/bin/env python3
"""Recompute the evidence summary from results.json.

Python, standard library only, like the rest of the collection
tooling: one script runs on Windows, macOS and Linux.
Usage: python3 tools/evidence_score.py evidence/results.json
"""
import json
import sys
from collections import defaultdict


def summarise(data):
    quality = defaultdict(list)
    tokens = defaultdict(int)
    questions = defaultdict(int)
    defects = defaultdict(lambda: [0, 0])
    for run in data["runs"]:
        arm = run["arm"]
        m = run["measures"]
        quality[arm].extend(m["decision_quality_judge_scores"])
        tokens[arm] += m["tokens_total_estimated"]
        questions[arm] += m["owner_questions_total"]
        defects[arm][0] += m["defects_found"]
        defects[arm][1] += m["defects_seeded"]
    out = {}
    for arm in quality:
        scores = quality[arm]
        out[arm] = {
            "decision_quality_mean": round(sum(scores) / len(scores), 2),
            "estimated_tokens_total": tokens[arm],
            "owner_questions_total": questions[arm],
            "defects": f"{defects[arm][0]}/{defects[arm][1]}",
        }
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    print(json.dumps(summarise(data), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
