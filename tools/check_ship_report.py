#!/usr/bin/env python3
"""Check a ship-check report for routing budget and certainty.

Two rules a report can be checked for mechanically:

1. Routing budget. The report names the skills it loaded on a
   "Skills loaded:" line. Loading everything is not a check, it
   is a token bill. The default budget is 6 skills in total,
   ship-check included. Raise it with --budget only with a reason
   recorded in the report.
2. Certainty. Every finding bullet that carries a severity also
   carries one certainty label: observed, inferred or unknown.
   Conditional evidence stated as certain is flagged: a secret in
   a repo is observed, whether it is live is unknown until the
   owner proves rotation, and the report must say so.

What this cannot check: whether the right skills were loaded, or
whether a label is honest. That stays with the reviewer.

Exit codes: 0 clean, 1 errors found, 2 bad usage.
No network. Nothing runs on import.
"""
import argparse
import re
import sys
from pathlib import Path

SEVERITIES = ("critical", "high", "medium", "low", "note")
CERTAINTIES = ("observed", "inferred", "unknown")
OVERCLAIMS = (
    re.compile(r"\battackers (have|hold|know)\b", re.I),
    re.compile(r"\bis a live\b", re.I),
    re.compile(r"\b(is|are) definitely\b", re.I),
    re.compile(r"\bguaranteed to\b", re.I),
)
HEDGES = ("whether", "if ", "treat it as", "treat as", "unknown",
          "cannot be proven", "not proven", "may ", "might ")


def check(text, budget=6):
    errors = []
    loaded = None
    for line in text.splitlines():
        if line.strip().lower().startswith("skills loaded:"):
            loaded = [name.strip() for name in
                      line.split(":", 1)[1].split(",") if name.strip()]
            break
    if loaded is None:
        errors.append("report has no 'Skills loaded:' line, so the "
                      "routing budget cannot be checked")
    elif len(loaded) > budget:
        errors.append(
            "routing budget exceeded: %d skills loaded, budget is %d. "
            "Load the few skills the evidence calls for and name the "
            "rest as not loaded, with the trigger that would load them"
            % (len(loaded), budget))
    in_findings = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            in_findings = "finding" in line.lower()
            continue
        stripped = line.strip()
        if in_findings and stripped.startswith(("- ", "* ")):
            lowered = stripped.lower()
            if any(word in lowered for word in SEVERITIES):
                if not any(word in lowered for word in CERTAINTIES):
                    errors.append(
                        "line %d: finding has a severity but no "
                        "certainty label (observed, inferred or "
                        "unknown)" % number)
        for pattern in OVERCLAIMS:
            if pattern.search(line) and not any(
                    hedge in line.lower() for hedge in HEDGES):
                errors.append(
                    "line %d: conditional finding stated as certain: "
                    "%s. Label what is observed, what is inferred "
                    "and what is unknown" % (number, stripped[:80]))
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("report", help="ship-check report, markdown")
    parser.add_argument("--budget", type=int, default=6,
                        help="max skills loaded, ship-check included")
    args = parser.parse_args(argv)
    path = Path(args.report)
    if not path.is_file():
        print("ERROR report does not exist: %s" % path)
        return 2
    errors = check(path.read_text(encoding="utf-8", errors="replace"),
                   budget=args.budget)
    for error in errors:
        print("ERROR " + error)
    print("FAIL %d error(s)" % len(errors) if errors else "PASS no errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
