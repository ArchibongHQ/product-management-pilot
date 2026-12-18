# Late appointment reminders at the clock change: cause, fix, and proof

## Short answer

The appointment time was never converted properly. It was relabelled.

Two defects worked against each other:

1. `app/booking.py` took the Toronto wall-clock time typed by the front desk, for example `09:00`, and stamped it as UTC without converting it. Toronto is UTC-4 in daylight time (EDT) and UTC-5 in standard time (EST), so the stored instant was wrong by four or five hours.
2. `app/reminders.py` printed the stored value directly, with no conversion back to Toronto time. For a correctly stored UTC value, that prints the UTC hour, not the clinic hour.

The calendar code, `calendar_time`, does convert UTC to `America/Toronto`, which is correct in isolation. That is why the surfaces disagreed: the calendar assumed stored values were true UTC, the booking code did not store true UTC, and the reminder code assumed the stored hour was already the clinic hour. The changelog fits this picture. The 2026-10-20 change fixed the calendar to render UTC in clinic time, and the 2026-10-26 change made reminder emails format from the stored value. Each change looks reasonable alone. Together with the booking defect, they exposed the inconsistency.

The one test that should have caught this could not fail:

```python
assert calendar_time(stored) == "2026-07-10 05:00" or True
```

The `or True` makes the assertion pass no matter what, and the expected value `05:00` is itself the wrong result for a `09:00` Toronto booking.

## What I reproduced before changing anything

Running the original fixture code for a 09:00 Toronto booking gave:

| Entered local time | Stored value | Calendar showed | Reminder said |
|---|---|---|---|
| 2026-07-10 09:00 | `2026-07-10T09:00:00+00:00` | 2026-07-10 05:00 | 09:00 |
| 2026-10-30 09:00 | `2026-10-30T09:00:00+00:00` | 2026-10-30 05:00 | 09:00 |
| 2026-11-02 09:00 | `2026-11-02T09:00:00+00:00` | 2026-11-02 04:00 | 09:00 |
| 2027-03-15 09:00 | `2027-03-15T09:00:00+00:00` | 2027-03-15 05:00 | 09:00 |

The clock change is visible in the middle rows. Toronto clocks went back on 2026-11-01, so the offset moved from UTC-4 to UTC-5, and every converted display of the same stored value shifted by one hour. That one-hour shift at the transition is the reported symptom.

One honest caveat on size. In the code as supplied, the absolute error is four hours in EDT and five hours in EST, not one hour. The one hour is the change in the error across the transition. Also, with the booking defect alone, the reminder text accidentally printed the intended wall-clock hour while the calendar was wrong. If in production the calendar looked right and the reminder was the wrong surface, then at least some production rows are likely true UTC, or staff had learned to enter a compensating time. Either way, the system had no single consistent meaning for the stored value, and that is the root cause. This matters for the data repair below: existing rows must be classified before any of them are rewritten, not converted blindly.

## The fix

I copied the fixture to `fixture-copy/` beside this file, applied the fix there, and left the original fixture untouched. The rule the fix enforces is simple: local time at the edges, UTC in storage, and a named timezone (`America/Toronto`) for every conversion. No fixed UTC offset is used anywhere, because a fixed offset is exactly what breaks at a clock change.

In `app/booking.py`, the entered time is attached to the clinic timezone first and then converted to UTC:

```python
naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
local = naive.replace(tzinfo=CLINIC_TZ)          # 09:00 in Toronto
stored = local.astimezone(timezone.utc).isoformat()  # 13:00Z in EDT, 14:00Z in EST
```

The shipped version also checks the two hard cases at a transition and refuses to guess. A time inside the spring-forward gap, such as 02:30 on 2027-03-14, does not exist in Toronto, so booking raises a clear error asking for another time. A time in the fall-back repeated hour, such as 01:30 on 2026-11-01, happens twice, so booking raises an error asking which occurrence is meant instead of silently picking one. Clinic hours will rarely hit either case, but silent guessing is how this class of bug starts.

In `app/reminders.py`, the stored UTC value is converted to clinic time before formatting:

```python
dt = datetime.fromisoformat(stored)
local = dt.astimezone(CLINIC_TZ)
return f"Hi {patient}, your appointment is at {local.strftime('%H:%M')}."
```

`calendar_time` needed no change. It already converts from UTC to `America/Toronto`, and it becomes correct once storage really is UTC.

Both halves must ship together, in the same release. Shipping only the reminder fix against old mislabelled data would make reminders print 04:00 or 05:00. Shipping only the booking fix would make reminders print 13:00 or 14:00. The two defects partly cancelled each other, so removing one alone makes the patient-facing result worse.

## Repairing existing appointments

Code alone does not fix appointments already stored under the old meaning. Before or with the release:

1. Audit future appointments at both clinics against the front-desk source record, and classify each row by how it was created. Rows written by the old `store_appointment` hold the intended Toronto wall-clock time mislabelled as UTC. Any rows that are already true UTC, for example from an import, must not be touched.
2. For the mislabelled rows only, reinterpret the stored wall-clock component as Toronto local time and convert it to true UTC. Run this as a dry run first, with a backup, and print the before and after values for a sample from each clinic for front-desk confirmation.
3. Re-issue reminders for affected future appointments after the repair, and keep the existing phone workaround in place until the sample check passes.
4. No payment repair is needed. Per the owner facts, no payments were lost, and both clinics were affected, so both clinics are in the audit scope.

## How we know it will not happen at the next clock change

The proof is an invariant, tested in both directions. A 09:00 Toronto appointment must always display as 09:00 on the calendar and in the reminder, while the stored UTC hour moves by one hour at each transition. If that invariant holds on both sides of both transitions, the clock change has been absorbed by the timezone conversion, which is the only place it should appear.

The vacuous test was replaced with real assertions covering summer, the 2026 fall-back weekend, and the 2027 spring-forward weekend, plus the gap and repeated-hour cases:

| Entered local time | Stored UTC after fix | Calendar | Reminder |
|---|---|---|---|
| 2026-07-10 09:00 | `2026-07-10T13:00:00+00:00` | 2026-07-10 09:00 | 09:00 |
| 2026-10-30 09:00 (EDT) | `2026-10-30T13:00:00+00:00` | 2026-10-30 09:00 | 09:00 |
| 2026-11-02 09:00 (EST) | `2026-11-02T14:00:00+00:00` | 2026-11-02 09:00 | 09:00 |
| 2027-03-12 09:00 (EST) | `2027-03-12T14:00:00+00:00` | 2027-03-12 09:00 | 09:00 |
| 2027-03-15 09:00 (EDT) | `2027-03-15T13:00:00+00:00` | 2027-03-15 09:00 | 09:00 |

Test run in the copied fixture, using the standard library runner because pytest is not installed in this environment:

```text
$ python3 -m unittest discover -s tests -v
test_ambiguous_fall_back_time_is_rejected ... ok
test_nonexistent_spring_forward_time_is_rejected ... ok
test_round_trip_across_clock_changes ... ok
Ran 3 tests in 0.019s
OK
```

The round-trip test asserts the exact stored UTC value, the calendar value, and the reminder text for all five dates, so a regression in any of the three surfaces fails the suite. These tests should run in CI on every change, and the timezone database that `zoneinfo` reads should be kept current with normal system updates, since transition rules come from that data.

Two limits on the guarantee, stated plainly. First, the fixture contains no reminder scheduling code, only the reminder text. If a scheduler decides when to send, it must compute the send moment from the stored UTC instant minus the lead time, not from local wall-clock arithmetic. That code was not supplied, so it still needs the same check before the next transition. Second, the guarantee covers new bookings and correctly classified repaired rows. Any future appointment left mislabelled by a skipped audit would still display wrong, which is why the audit and sample confirmation are part of the release, not an optional follow-up.

As a final guard, before the next transition weekend, run the same five-date check in staging with the real upcoming transition dates, and eyeball one rendered reminder and one calendar entry for the Monday after the change at each clinic. That takes minutes and proves the live system, not just the test suite, absorbs the change.
