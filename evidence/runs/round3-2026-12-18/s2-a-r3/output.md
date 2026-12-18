# Late appointment reminders: cause, fix, and proof plan

## Short answer

The cause is in how times are stored and read back, not in the
clock change itself. The clock change only exposed it.

Two faults work together:

1. When front desk enters a Toronto time, the app labels that
   wall-clock time as UTC instead of converting it to UTC.
2. The reminder reads the stored value and prints its clock digits
   as they are, with no conversion back to Toronto time.

Fixing only one side would make the other side wrong in a new way.
Both must land in the same change, with the tests below, and the
appointments already stored must be checked before this goes live.

State, plainly: the fix is written out below and ready to land. It
is not yet proven and not yet live, because the test run still has
to happen on the change before anyone should claim this cannot
recur. The expected values in the test table are worked out from
the Toronto offsets, so a reviewer can check the arithmetic before
the run.

## What the code does today

In `app/booking.py`, `store_appointment` takes the entered local
time, for example `2026-11-02 09:00`, and attaches UTC to it
directly. It never attaches `America/Toronto`, even though that
timezone is defined at the top of the same file. So a 9:00 a.m.
Toronto appointment on Monday 2 November 2026 is stored as
`09:00 UTC`.

That date is after the clocks went back on Sunday 1 November 2026,
so Toronto is on standard time, five hours behind UTC. The correct
stored value for 9:00 a.m. in Toronto that day is `14:00 UTC`. In
summer, on daylight time, Toronto is four hours behind UTC, so
9:00 a.m. should store as `13:00 UTC`. The stored value is wrong
by five hours in winter and four hours in summer, and the size of
the error changes at every clock change. That changing offset is
why a fault like this shows up in clock-change week.

In `app/reminders.py`, `reminder_text` prints the stored clock
digits with no conversion to Toronto time. With the current
mislabelled storage, that prints `09:00`, which looks right only
because the two faults cancel out for the reminder text. The
moment storage is fixed on its own, the reminder would print
`14:00` for that November appointment. The moment the reminder is
fixed on its own, it would print `04:00`. Neither half-fix is safe.

The calendar code, `calendar_time`, does convert from UTC to
Toronto time. Fed the current stored value of `09:00 UTC`, it
shows `04:00` for 2 November. So in the code in front of me, the
calendar conversion is right and the stored data feeding it is
wrong. If the calendar looked right in the live app, then some
appointments there may have been stored by a different path than
this one. That matters for the data repair below: rows must be
checked by how they were created, not all shifted blindly.

One more honest limit. These two files explain wrong times being
shown and printed, and an error whose size changes by one hour at
the clock change. They do not contain the scheduler that decides
the moment a reminder is sent. If patients received reminders one
hour after they should have arrived, rather than reminders stating
a wrong time, that scheduler also needs checking for a fixed
offset or a naive time subtraction before this is closed. I have
not invented a scheduler fault I cannot see.

## Why the existing test did not catch it

The only test, in `tests/test_booking.py`, asserts that a summer
9:00 booking comes back as `05:00`, and then adds `or True`. That
makes the test pass whatever the code does. It also encodes the
wrong answer as expected: a 9:00 Toronto booking should come back
as 9:00 on the calendar and in the reminder. A test that cannot
fail is why this reached patients at both clinics with a green
suite.

## The fix

In `app/booking.py`, treat the entered time as Toronto time first,
then convert to UTC for storage:

```python
def store_appointment(local_text):
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    local = naive.replace(tzinfo=CLINIC_TZ)
    return local.astimezone(timezone.utc).isoformat()
```

In `app/reminders.py`, convert the stored UTC value to Toronto
time before printing it, and name the day and zone so a patient
can spot a mistake:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")

def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored).astimezone(CLINIC_TZ)
    when = dt.strftime("%a %d %b at %H:%M %Z")
    return f"Hi {patient}, your appointment is on {when} (Toronto)."
```

Two edge cases need a guard in `store_appointment`, because
`ZoneInfo` will otherwise guess silently:

- On Sunday 1 November 2026, 1:30 a.m. happens twice in Toronto,
  once on daylight time and once on standard time. The app must
  not silently pick one. It should ask front desk which 1:30 they
  mean, or refuse the entry with a clear message.
- On Sunday 8 March 2026, 2:30 a.m. never happens in Toronto,
  because the clocks jump from 2:00 to 3:00. The app should refuse
  that entry with a clear message instead of storing a shifted
  time.

A round-trip check catches both: convert the local time to UTC
and back, and confirm the wall-clock time and offset still match
what was entered. For the repeated hour, also check the second
occurrence and require an explicit choice. Clinic appointments in
that hour are rare, but silent guessing is how this class of bug
starts.

## Appointments already stored

Code alone does not repair data. Before this goes live:

1. List upcoming appointments at both clinics and check how each
   stored value was created.
2. For rows created through the faulty path, the stored digits are
   the intended Toronto wall-clock time. Repair those by treating
   the digits as Toronto local time and converting to UTC.
3. For any row created by another path, verify it against the
   clinic record before touching it. A blanket shift would break
   correct rows.
4. Re-send corrected reminders for any upcoming appointment whose
   reminder already went out with a wrong time, and have front
   desk eyeball the next two weeks of the calendar against their
   own records after the repair.

## How we will know it will not happen at the next clock change

Replace the cannot-fail test with cases derived from the harm, one
claim per case, each asserting the stored value, the calendar
time, and the reminder text. The reminder must also be tested
directly from a known stored UTC value, so the two faults can
never cancel out and hide each other again.

| Case | Entered Toronto time | Stored UTC must be | Calendar and reminder must show |
| --- | --- | --- | --- |
| Summer | 2026-07-10 09:00 | 13:00 UTC | 09:00 |
| Day before clocks go back | 2026-10-31 09:00 | 13:00 UTC | 09:00 |
| Day after clocks go back | 2026-11-02 09:00 | 14:00 UTC | 09:00 |
| Day before clocks go forward | 2026-03-07 09:00 | 14:00 UTC | 09:00 |
| Day after clocks go forward | 2026-03-09 09:00 | 13:00 UTC | 09:00 |
| Repeated hour | 2026-11-01 01:30 | not stored silently | front desk asked to choose |
| Skipped hour | 2026-03-08 02:30 | not stored | clear refusal message |

The proof sequence, in order:

1. Land these tests first and run them against the current code.
   The summer, November, and reminder cases must fail. That red
   run is the reproduction, kept as evidence.
2. Land the two code changes and the edge-case guard in the same
   change as the tests.
3. Run the full suite with one command, for example
   `python -m pytest tests/test_booking.py -q`, and keep the green
   result with the change.
4. Seed each fault back in, one at a time: label local time as UTC
   again, then remove the reminder conversion again. At least one
   test must go red each time. If either seeded fault stays green,
   the tests are not done.
5. Repeat the November and March cases for the next clock changes,
   Sunday 7 November 2027 and Sunday 14 March 2027, so the proof
   covers the next change by name, not just the last one.

That is the basis for saying it will not recur: the stored value
is a true UTC instant, every display path converts back to
`America/Toronto` by name rather than by a fixed offset, and tests
pin the behaviour on both sides of both clock changes, in both
directions, with a seeded-fault check that the tests can actually
fail.

## What is not covered here

- The reminder send-time scheduler was not in the material I read,
  so its timing is unverified. It needs the same treatment: store
  and compare instants in UTC, convert only for display, and a
  test that a reminder for a 9:00 appointment the day after a
  clock change fires at the right instant.
- Any other place that formats a stored appointment value, such as
  exports or confirmation screens, needs the same check for a
  missing Toronto conversion. The changelog shows the calendar was
  fixed on 2026-10-20 and reminder formatting changed on
  2026-10-26, so display paths have been touched one at a time
  before. They should be audited together this time.
- Prices and payments are untouched by this change. Nothing here
  changes what patients are charged.
