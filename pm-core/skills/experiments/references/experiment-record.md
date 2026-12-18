# Experiment Record

Detail for the experiments skill. Load when writing the record
before a run. The same shape suits a metrics definition check:
a metric with no baseline or guardrail is not ready to judge
anything.

## Fields

Write the record as JSON so the checker script can validate
it. Field meanings:

- hypothesis: one sentence. Audience, change, expected effect,
  reason. It must be possible for this to be wrong.
- audience: who is exposed, narrowly enough to recruit or
  select them.
- smallest_run: the least build, fewest people, shortest time
  that can cross the success or kill line.
- metric: an object with name, definition, baseline, and unit.
  Definition follows the metrics skill: numerator, denominator,
  who counts, window, source. Baseline is a measured number,
  never a guess.
- guardrails: a list of metric names with bounds, written as
  plain strings. At least one. Each names what must not break.
- success_criteria: the smallest effect worth acting on, stated
  against the baseline.
- kill_criteria: the result at which the idea stops, shrinks,
  or returns to discovery.
- decision_date: the date the owner decides from the result.
  ISO date form, for example 2027-01-15.

Optional: target, a number the owner hopes to reach. A target
never replaces the success line, and it is meaningless without
the baseline, so the checker requires the baseline first.

## Clean example

```json
{
  "hypothesis": "For new clinic admins, a setup checklist raises completed first bookings because the next step is always visible.",
  "audience": "New clinic admins in their first week",
  "smallest_run": "Checklist shown to half of new clinics for two weeks, no other change",
  "metric": {
    "name": "Completed first bookings per new clinic",
    "definition": "Bookings marked completed in week one, divided by new clinics with a slot open that week, test clinics excluded",
    "baseline": 1.8,
    "unit": "bookings per clinic"
  },
  "guardrails": ["Support tickets per new clinic stay at or below baseline"],
  "success_criteria": "At least 2.4 bookings per clinic, guardrails inside bounds",
  "kill_criteria": "Below 2.0 bookings per clinic after two full weeks",
  "decision_date": "2027-01-15"
}
```

## Checking

Run the checker before the experiment starts:

```text
python3 scripts/check_record.py record.json
```

Exit code 0 means the record shape is complete. Exit code 1
lists each defect: missing fields, empty text, a baseline that
is not a number, success and kill lines that say the same
thing, or no guardrail. Exit code 2 means the file could not
be read as JSON at all.

The checker validates shape, not wisdom. A complete record can
still test a weak idea. That judgement stays with the owner.
