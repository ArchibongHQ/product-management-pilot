# Late appointment reminders: cause, fix, and proof for the next clock change

## Verdict

Fixed in a copy of the supplied code and proven by tests that fail on
the old code and pass on the new code. It is not live yet. Deploy the
code fix and the stored-data repair together, in the order set out
below. Deploying the code alone would make old appointments display
at the wrong clinic time until their stored values are repaired.

Both clinics are affected. No payments were lost, so no refund work
follows from this. Use the existing phone workaround for patients
with imminent appointments until the repair is verified in live data.

## Cause

There were two linked defects, plus a test that could not fail.

1. **Storage tagged clinic wall time as UTC.** In `app/booking.py`,
   `store_appointment` took the front-desk entry, for example
   `2026-11-02 09:00` Toronto time, and did
   `naive.replace(tzinfo=timezone.utc)`. That does not convert
   anything. It labels 09:00 Toronto as 09:00 UTC. The true instant
   for 09:00 in Toronto on that date is 14:00 UTC, because Toronto
   is on standard time, five hours behind UTC, after the autumn
   clock change. In summer the gap is four hours, so the same entry
   should store as 13:00 UTC.

2. **The reminder printed the stored digits without converting.**
   In `app/reminders.py`, `reminder_text` formatted the stored value
   directly. That accidentally printed `09:00`, matching what the
   front desk typed, even though the stored instant was wrong. The
   two errors masked each other in the reminder text while any
   scheduling based on the stored instant used the wrong moment.

3. **The calendar path did convert.** `calendar_time` converts the
   stored UTC value to `America/Toronto`, which is correct behaviour
   for a true UTC value. Fed the mislabelled value, it shows 05:00
   in summer and 04:00 in winter for a 09:00 booking. The changelog
   shows the calendar conversion landed on 2026-10-20 and the
   reminder formatting change on 2026-10-26, just before the clock
   change. That sequence split the two views of the same appointment
   apart, and the offset each view used changed by one hour when the
   clocks changed. That one-hour step at the transition is the
   visible symptom.

4. **The only test was vacuous.** `tests/test_booking.py` asserted
   `calendar_time(stored) == "2026-07-10 05:00" or True`. The
   `or True` makes it pass for every possible result, including the
   wrong one it was already producing. It also recorded the wrong
   expected time, 05:00 for a 09:00 booking, as if that were normal.

One honest limit: the supplied code contains no reminder scheduler
and no send logs, so the exact send-time arithmetic behind
"one hour late" cannot be traced end to end from this fixture
alone. The defects above are proven by running the code, and they
fully explain a one-hour shift appearing at the clock change. Before
closing the incident, check the scheduler job and its logs for the
affected week and confirm it derives send time from the stored
instant with no extra fixed offset of its own. If it carries a fixed
offset, remove it and let the stored UTC instant drive the schedule.

## The fix

`app/booking.py`: attach the clinic zone first, then convert to UTC.
Refuse times that do not occur in the spring-forward gap and times
that occur twice in the fall-back repeat, instead of silently
picking one. Refuse stored values with no timezone instead of
guessing.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")

def store_appointment(local_text):
    # Front desk enters clinic local time, for example "2026-11-02 09:00".
    # Attach the clinic zone first, then convert that instant to UTC.
    # Tagging the wall time as UTC was the defect.
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    candidates = []
    for fold in (0, 1):
        local = naive.replace(tzinfo=CLINIC_TZ, fold=fold)
        utc = local.astimezone(timezone.utc)
        # A real local time round-trips back to the same wall time.
        # A spring-forward gap time does not.
        if utc.astimezone(CLINIC_TZ).replace(tzinfo=None) == naive:
            if utc not in candidates:
                candidates.append(utc)
    if not candidates:
        raise ValueError(f"{local_text} does not occur in America/Toronto (clock change gap)")
    if len(candidates) > 1:
        raise ValueError(f"{local_text} occurs twice in America/Toronto (clock change repeat); front desk must pick a time outside the repeated hour or record the offset explicitly")
    return candidates[0].isoformat()

def _parse_stored(stored):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("stored appointment has no timezone; refusing to guess")
    return dt

def calendar_time(stored):
    return _parse_stored(stored).astimezone(CLINIC_TZ).strftime("%Y-%m-%d %H:%M")
```

`app/reminders.py`: convert the stored UTC instant to clinic time
before formatting, so the patient reads Toronto time.

```python
from datetime import datetime
from app.booking import CLINIC_TZ

def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("stored appointment has no timezone; refusing to guess")
    # Stored values are UTC instants. Patients read clinic time.
    local = dt.astimezone(CLINIC_TZ)
    return f"Hi {patient}, your appointment is at {local.strftime('%H:%M')}."
```

The rule from now on, stated once for every future change: store
instants in UTC, convert at the edges. Entry converts Toronto to
UTC. Calendar and reminder convert UTC to Toronto. No fixed hour
offsets anywhere, because the Toronto offset itself changes twice a
year. The named zone `America/Toronto` carries the clock-change
rules, so the code does not need to know the dates.

## Repairing appointments already stored

Code alone does not repair rows written by the old path. Their
digits are the intended Toronto wall time with a false UTC label, so
each one must be reinterpreted: read the wall time, attach
`America/Toronto`, convert to UTC. A stored
`2026-11-02T09:00:00+00:00` becomes `2026-11-02T14:00:00+00:00`. A
stored summer `2026-07-10T09:00:00+00:00` becomes
`2026-07-10T13:00:00+00:00`.

Do this in a controlled sequence:

1. Identify only rows created through the faulty `store_appointment`
   path, by creation source and date range. Rows that arrived by any
   correct route must not be converted, or the repair would shift
   good appointments by four or five hours. If provenance cannot be
   separated for some rows, reconcile those against front-desk
   records before touching them. Do not mass-convert on a guess.
2. Back up the appointments table. Run the repair as a dry run
   first and report the count per clinic, with samples from summer,
   winter, and both sides of the clock change.
3. Pause reminder sending. Deploy the code fix and run the repair
   in the same window, so no reminder is sent from a half-repaired
   state. Mark repaired rows with a migration version so a rerun
   cannot shift them a second time.
4. Verify after the repair: row count unchanged, every repaired
   appointment renders in calendar and reminder at the wall time the
   front desk entered, and a sample of upcoming appointments at both
   clinics matches the front-desk record. Phone-confirm the nearest
   appointments using the existing workaround.
5. Resume reminders and watch the first send batch against intended
   times before calling it done.

Rollback is the backup plus the previous code version, restored
together. Restoring one without the other recreates the mismatch.

## Proof

New tests were written first and run against the old code. They
failed with 8 failures, including storing `2026-11-02 09:00` as
`09:00 UTC` instead of `14:00 UTC`. The same tests pass on the
fixed code: 4 tests, all green, run with
`python3 -m unittest discover -s tests -v`.

The cases assert the full round trip, entered wall time to stored
UTC to calendar and reminder text, on both sides of both clock
changes:

| Entered Toronto time | Stored UTC | Calendar and reminder |
| --- | --- | --- |
| 2026-03-07 09:00, before spring forward | 14:00 UTC | 09:00 |
| 2026-03-09 09:00, after spring forward | 13:00 UTC | 09:00 |
| 2026-07-10 09:00, summer | 13:00 UTC | 09:00 |
| 2026-10-31 09:00, before fall back | 13:00 UTC | 09:00 |
| 2026-11-02 09:00, after fall back | 14:00 UTC | 09:00 |

Plus three refusal cases: `2026-03-08 02:30`, which never occurs;
`2026-11-01 01:30`, which occurs twice; and a stored value with no
timezone. Each must raise instead of silently booking the wrong
moment. The old vacuous assertion is deleted, not weakened.

## How we know the next clock change is safe

- The transition cases above run in the normal test suite on every
  change, so a regression goes red before release, in any month,
  not only near a clock change. Because the old code fails these
  tests and the new code passes them, the tests are proven able to
  catch this exact defect.
- Add a synthetic check in staging a week before each clock change:
  book a sample 09:00 appointment for the Monday after the change,
  and assert the stored UTC, calendar time, reminder text, and
  scheduled send instant. Alert a named owner and a backup if any
  value differs. A green home page would not catch this class of
  failure, so the check exercises the real booking journey.
- Log, for every reminder sent, the stored UTC instant, the rendered
  Toronto time, and the intended versus actual send time. Alert when
  send lag exceeds a few minutes. That turns the next silent shift
  into a same-day alert instead of a patient complaint.
- Keep the timezone database current with normal system updates and
  rerun the suite after those updates. The zone rules live in that
  database, and the tests pin the expected behaviour if it changes.
- Record this incident with dates, detection, cause, fix, and the
  data-repair counts, so the next person starts from evidence.

Residual risk, stated plainly: the scheduler and live data were not
in the supplied fixture. The code fix, the repair plan, and the
tests are proven on the copy. Live proof still owed is the
scheduler check, the dry-run repair counts per clinic, and the
first watched reminder batch after deployment.
