#!/usr/bin/env python3
"""Tests for check_record.py.

One clean record must pass untouched. Seeded defects must each
be caught: missing kill criteria, missing baseline, a baseline
that is not a number, a target set before any baseline, empty
hypothesis, identical success and kill lines, no guardrail,
and a metric definition too short to be exact.

Run: python3 -m unittest test_check_record -v
Standard library only. Python 3.9 or later.
"""

import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from check_record import validate_record

CLEAN = {
    "hypothesis": (
        "For new clinic admins, a setup checklist raises completed "
        "first bookings because the next step is always visible."
    ),
    "audience": "New clinic admins in their first week",
    "smallest_run": "Checklist shown to half of new clinics for two weeks",
    "metric": {
        "name": "Completed first bookings per new clinic",
        "definition": (
            "Bookings marked completed in week one, divided by new "
            "clinics with a slot open that week, test clinics excluded"
        ),
        "baseline": 1.8,
        "unit": "bookings per clinic",
    },
    "guardrails": ["Support tickets per new clinic stay at or below baseline"],
    "success_criteria": "At least 2.4 bookings per clinic, guardrails held",
    "kill_criteria": "Below 2.0 bookings per clinic after two full weeks",
    "decision_date": "2027-01-15",
}


def seeded(mutate):
    record = copy.deepcopy(CLEAN)
    mutate(record)
    return validate_record(record)


class CleanRecordTest(unittest.TestCase):
    def test_clean_record_passes_untouched(self):
        self.assertEqual(validate_record(copy.deepcopy(CLEAN)), [])

    def test_clean_record_with_target_passes(self):
        record = copy.deepcopy(CLEAN)
        record["target"] = 2.6
        self.assertEqual(validate_record(record), [])


class SeededDefectTest(unittest.TestCase):
    def test_missing_kill_criteria_caught(self):
        defects = seeded(lambda r: r.pop("kill_criteria"))
        self.assertTrue(any("kill_criteria" in d for d in defects))

    def test_missing_baseline_caught(self):
        defects = seeded(lambda r: r["metric"].pop("baseline"))
        self.assertTrue(any("baseline" in d for d in defects))

    def test_baseline_not_a_number_caught(self):
        defects = seeded(lambda r: r["metric"].update(baseline="about two"))
        self.assertTrue(any("baseline" in d for d in defects))

    def test_target_before_baseline_caught(self):
        def mutate(record):
            record["metric"].pop("baseline")
            record["target"] = 2.6

        defects = seeded(mutate)
        self.assertTrue(any("target set before baseline" in d for d in defects))

    def test_empty_hypothesis_caught(self):
        defects = seeded(lambda r: r.update(hypothesis="  "))
        self.assertTrue(any("hypothesis" in d for d in defects))

    def test_identical_success_and_kill_caught(self):
        defects = seeded(lambda r: r.update(kill_criteria=r["success_criteria"]))
        self.assertTrue(any("identical" in d for d in defects))

    def test_no_guardrail_caught(self):
        defects = seeded(lambda r: r.update(guardrails=[]))
        self.assertTrue(any("guardrail" in d for d in defects))

    def test_vague_metric_definition_caught(self):
        defects = seeded(lambda r: r["metric"].update(definition="bookings"))
        self.assertTrue(any("definition too short" in d for d in defects))

    def test_missing_metric_object_caught(self):
        defects = seeded(lambda r: r.pop("metric"))
        self.assertTrue(any("metric" in d for d in defects))


if __name__ == "__main__":
    unittest.main()
