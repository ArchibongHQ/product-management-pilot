#!/usr/bin/env python3
"""Validate an experiment record before the run starts.

The record is a small JSON object: hypothesis, audience,
smallest run, a metric with an exact definition and a measured
baseline, guardrails, and success and kill criteria set before
running. The same shape checks a metrics definition, because a
metric with no baseline or guardrail cannot judge anything.

Usage:
    python3 check_record.py record.json

Exit codes: 0 clean, 1 defects listed, 2 file unreadable.
Standard library only. Python 3.9 or later.
"""

import json
import sys

TEXT_FIELDS = (
    "hypothesis",
    "audience",
    "smallest_run",
    "success_criteria",
    "kill_criteria",
    "decision_date",
)

METRIC_TEXT_FIELDS = ("name", "definition", "unit")


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_record(record):
    """Return a list of defect strings. Empty list means clean."""
    defects = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]

    for field in TEXT_FIELDS:
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            defects.append("missing or empty text field: " + field)

    success = record.get("success_criteria")
    kill = record.get("kill_criteria")
    if (
        isinstance(success, str)
        and isinstance(kill, str)
        and success.strip()
        and success.strip().lower() == kill.strip().lower()
    ):
        defects.append("success_criteria and kill_criteria are identical")

    metric = record.get("metric")
    if not isinstance(metric, dict):
        defects.append("missing metric object")
    else:
        for field in METRIC_TEXT_FIELDS:
            value = metric.get(field)
            if not isinstance(value, str) or not value.strip():
                defects.append("missing or empty metric field: " + field)
        definition = metric.get("definition")
        if isinstance(definition, str) and 0 < len(definition.split()) < 5:
            defects.append(
                "metric definition too short to be exact: "
                "state numerator, denominator, who counts, window"
            )
        if "baseline" not in metric:
            defects.append("missing metric baseline: measure before target")
        elif not _is_number(metric["baseline"]):
            defects.append("metric baseline must be a measured number")

    if "target" in record:
        if not _is_number(record["target"]):
            defects.append("target must be a number")
        if not isinstance(metric, dict) or not _is_number(metric.get("baseline")):
            defects.append("target set before baseline: baseline comes first")

    guardrails = record.get("guardrails")
    if not isinstance(guardrails, list) or not guardrails:
        defects.append("missing guardrails: at least one bound that must not break")
    elif any(not isinstance(item, str) or not item.strip() for item in guardrails):
        defects.append("every guardrail must be non-empty text")

    return defects


def main(argv):
    if len(argv) != 2:
        print("usage: python3 check_record.py record.json", file=sys.stderr)
        return 2
    try:
        with open(argv[1], "r", encoding="utf-8") as handle:
            record = json.load(handle)
    except (OSError, ValueError) as error:
        print("cannot read record: " + str(error), file=sys.stderr)
        return 2
    defects = validate_record(record)
    if defects:
        for defect in defects:
            print("defect: " + defect)
        return 1
    print("clean: record complete, criteria set before running")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
