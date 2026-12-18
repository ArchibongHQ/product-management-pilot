# Late appointment reminders at the clock change: cause, fix, and proof

## Short answer

The booking code never converted Toronto time to UTC. It took the local
time front desk typed, for example 09:00, and simply labelled it as UTC.
The calendar then converted that stored value back to Toronto time
correctly, so it showed 05:00 in summer (EDT, UTC-4) and 04:00 in winter
(EST, UTC-5). The reminder code did no conversion at all, so it printed
the stored hour, 09:00, which matched what front desk typed only by
accident. Two errors were cancelling each other out in the reminder text
while the stored instant itself was wrong by four hours, then five hours
after the clocks went back. That one-hour growth in the error is why the
problem surfaced in clock-change week.

The fix is to interpret the entered time in `America/Toronto` first, then
convert it to UTC for storage, and to convert back to Toronto time in both
the calendar and the reminder. Fixed code and tests are below, run in a
copy of the fixture. The original fixture was not edited.

## One thing in the report does not match this code, and it matters

You said the calendar looked right and reminders were one hour late. The
code in the fixture produces something bigger: a 09:00 booking shows as
05:00 on the calendar before the clock change and 04:00 after it, while
the reminder text says 09:00. So either the report describes the change
(the error grew by exactly one hour when the clocks went back), or the
production system has a part that is not in this fixture, such as the
reminder scheduler or a different storage path, or production code differs
from the fixture.

I have fixed every defect the fixture actually contains. Before anyone
migrates production data, sample real stored records from both clinics and
compare them with front-desk booking records. That check confirms which
records were written by the buggy path. A blanket shift of every record
would break any record that was stored correctly by another path.

## The cause, step by step

In `app/booking.py`, the old code was:

```python
naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
return naive.replace(tzinfo=timezone.utc).isoformat()
```

`replace(tzinfo=...)` does not convert anything. It attaches a label. A
09:00 Toronto appointment was stored as `09:00+00:00`, claiming it happens
at 09:00 UTC, which is 05:00 EDT or 04:00 EST in Toronto. The correct
stored values are `13:00+00:00` in summer and `14:00+00:00` in winter.

In `app/reminders.py`, the old code formatted the stored value directly:

```python
dt = datetime.fromisoformat(stored)
return f"Hi {patient}, your appointment is at {dt.strftime('%H:%M')}."
```

No conversion to clinic time. Against a correctly stored UTC value this
would print 13:00 or 14:00 to the patient. It only looked right because
the stored value was wrong in the opposite direction.

The changelog fits this picture. On 2026-10-20 the calendar was fixed to
render stored UTC values in clinic time, which exposed the bad stored
values on the calendar. On 2026-10-26 reminder emails were changed to
format from the stored value, still without converting to clinic time.
Neither change touched the actual root cause in `store_appointment`.

The one existing test could not catch any of this:

```python
assert calendar_time(stored) == "2026-07-10 05:00" or True
```

The `or True` makes the assertion pass no matter what. It even contains
the wrong expected value, 05:00 for a 09:00 booking, and still passes.
That test has been replaced.

Measured behaviour of the old code, run before fixing:

| Front desk entered | Stored | Calendar showed | Reminder said |
| --- | --- | --- | --- |
| 2026-07-10 09:00 | 09:00 UTC | 05:00 | 09:00 |
| 2026-10-30 09:00 | 09:00 UTC | 05:00 | 09:00 |
| 2026-11-02 09:00 | 09:00 UTC | 04:00 | 09:00 |

## The fix

`app/booking.py`:

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")


def _parse_stored(stored):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("Stored appointment must include a UTC offset")
    return dt


def store_appointment(local_text, fold=None):
    """Convert clinic local wall time to the UTC instant that is stored.

    Front desk enters clinic local time, for example "2026-11-02 09:00".
    That wall time must first be interpreted in America/Toronto, then
    converted to UTC. Tagging it as UTC directly stores the wrong instant.

    fold is only for the repeated hour when clocks go back (for example
    01:30 occurs twice): fold=0 is the first (EDT) occurrence, fold=1 the
    second (EST). Without it, an ambiguous time is rejected rather than
    guessed. A wall time that never occurs when clocks go forward
    (for example 02:30 on spring-forward day) is always rejected.
    """
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    candidates = []
    for f in (0, 1):
        aware = naive.replace(tzinfo=CLINIC_TZ, fold=f)
        round_tripped = (
            aware.astimezone(timezone.utc)
            .astimezone(CLINIC_TZ)
            .replace(tzinfo=None)
        )
        if round_tripped == naive:
            candidates.append(aware)
    if not candidates:
        raise ValueError(
            f"{local_text} does not occur in America/Toronto "
            "(clocks go forward over it); pick a real local time"
        )
    distinct = {c.astimezone(timezone.utc) for c in candidates}
    if len(distinct) > 1:
        if fold is None:
            raise ValueError(
                f"{local_text} occurs twice in America/Toronto "
                "(clocks go back over it); specify fold=0 for the first "
                "occurrence or fold=1 for the second"
            )
        chosen = naive.replace(tzinfo=CLINIC_TZ, fold=fold)
    else:
        chosen = candidates[0]
    return chosen.astimezone(timezone.utc).isoformat()


def calendar_time(stored):
    dt = _parse_stored(stored)
    return dt.astimezone(CLINIC_TZ).strftime("%Y-%m-%d %H:%M")
```

`app/reminders.py`:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")


def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("Stored appointment must include a UTC offset")
    local = dt.astimezone(CLINIC_TZ)
    return (
        f"Hi {patient}, your appointment is at "
        f"{local.strftime('%H:%M %Z')}."
    )
```

Notes on the choices in this fix:

- No fixed offset anywhere. The offset comes from the `America/Toronto`
  rules for the appointment date, so EDT and EST are both handled and the
  code does not need editing at each clock change.
- The reminder now carries the abbreviation, for example `09:00 EST`, so
  a patient can never be misled during the repeated hour.
- Two edge cases are handled instead of guessed. When clocks go back,
  01:30 happens twice; the booking is rejected unless front desk picks
  the first or second occurrence. When clocks go forward, 02:30 never
  happens; the booking is rejected with a plain message. Clinics are
  unlikely to book at those hours, but silently storing a wrong instant
  is how this incident started.
- A stored value with no offset is rejected in both readers, so a naive
  value can never slip through and be printed as if it were local time.

## Existing appointments: repair the data, carefully

Fixing the code does not fix appointments already stored. Records written
by the buggy path hold Toronto wall time mislabelled as UTC. For those
records the repair is to reinterpret the stored wall-clock fields as
Toronto local time and convert properly, which is exactly what the new
`store_appointment` does with the stored date and time text. Do not apply
a fixed four or five hour shift; the correct shift depends on the date,
and reinterpretation handles that.

Safe order of operations:

1. Back up the appointment table.
2. Sample records from both clinics against front-desk records to confirm
   which rows came through the buggy path, and check whether any other
   path stored correct UTC values. Only migrate rows proven to be from
   the buggy path. Any row in the repeated fall-back hour gets checked by
   hand.
3. Dry-run the migration and report counts by clinic and date, with a
   before and after sample, before writing anything.
4. Migrate future appointments first, then past ones if records or
   reporting need them.
5. Re-send corrected reminders for upcoming appointments at both clinics
   and keep the phone confirmation workaround running until the corrected
   reminders are confirmed received. Check last week's no-shows and late
   arrivals at both clinics so affected patients can be rebooked without
   penalty. No payments were lost, so there is nothing to refund; if any
   late or no-show fee in Canadian dollars was charged because of this,
   waive it.

## How we know it will not happen again at the next clock change

The next Toronto clock change is spring forward on 2027-03-14, then fall
back on 2027-11-07. The proof has four layers.

First, pinned tests at the transitions. The replaced test suite asserts
exact stored UTC values and exact calendar and reminder output on both
sides of both kinds of change:

| Entered (Toronto) | Stored (UTC) | Calendar | Reminder |
| --- | --- | --- | --- |
| 2026-07-10 09:00 | 13:00 | 09:00 | 09:00 EDT |
| 2026-10-31 09:00 | 13:00 | 09:00 | 09:00 EDT |
| 2026-11-02 09:00 | 14:00 | 09:00 | 09:00 EST |
| 2027-03-13 09:00 | 14:00 | 09:00 | 09:00 EST |
| 2027-03-15 09:00 | 13:00 | 09:00 | 09:00 EDT |

Plus tests that 2026-11-01 01:30 requires an explicit first or second
choice and stores 05:30 UTC or 06:30 UTC accordingly, that
2027-03-14 02:30 is rejected, and that naive stored values are rejected.
All 4 tests pass, and they pass with the server timezone set to UTC and
with it set to America/Toronto, so the result does not depend on where
the code runs.

Second, a round-trip sweep: for every day across two years, entering
09:00 stores a UTC instant that the calendar and the reminder both render
back as 09:00 Toronto time. 730 days checked, all passed. This is the
property patients and front desk actually care about, stated directly.

Third, close the gaps the fixture does not show. The reminder scheduler
is not in the fixture, so audit it before the next change: send time must
be computed from the stored UTC instant, never from a wall-clock time or
the server's local timezone. In staging, freeze the clock either side of
2027-03-14 and send test reminders to staff, checking both the send time
and the printed time. Keep the system timezone database updated, since
`zoneinfo` reads its rules from there; a stale database is the one way
correct code can still use wrong rules.

Fourth, watch it in production. Add a check that flags any appointment
where the reminder time and calendar time disagree, and review it daily
for the week either side of each clock change. If that check had existed,
this would have been caught the day the calendar was fixed in October,
before patients were affected.

## What was done here

The fixture was copied, the fix and new tests were written in the copy,
and the tests and the 730-day sweep were run there. The original fixture
files were not modified. Production deployment, the scheduler audit, and
the data migration still need the live system, in the order set out
above.
