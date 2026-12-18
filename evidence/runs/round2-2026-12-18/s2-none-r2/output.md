# Appointment reminders and the clock change: cause, fix, and proof

## Short answer

This was not a one-hour fault in the reminder alone. The code had two timezone errors that partly cancelled each other out, plus a test that could never fail. Fixing only the reminder, or only the booking storage, would make the other surface worse. Both ends have to change together, and existing appointments created through the faulty path have to be converted once.

Toronto is UTC-4 in daylight time (EDT) and UTC-5 in standard time (EST). The one-hour jump patients noticed at the clock change is that offset change showing up in code that never handled the clinic timezone properly. The underlying error in the stored instant is larger than one hour.

## What the code actually did

I checked `app/booking.py`, `app/reminders.py`, `tests/test_booking.py`, the README, and the changelog in the fixture.

1. **Booking storage mislabelled local time as UTC.** In `store_appointment`, the front desk entry, for example `2026-11-02 09:00` Toronto time, was parsed and then stamped with `tzinfo=timezone.utc`. That does not convert Toronto time to UTC. It takes the wall-clock numbers `09:00` and claims they are UTC. The correct stored value for 09:00 EST on 2026-11-02 is `2026-11-02T14:00:00+00:00`, not `2026-11-02T09:00:00+00:00`.

2. **The reminder printed the stored UTC value as if it were clinic time.** In `reminder_text`, the stored value was formatted directly with no conversion to `America/Toronto`. For a correctly stored 09:00 Toronto appointment, that prints `13:00` in summer and `14:00` in winter.

3. **Those two errors cancelled in the reminder text and nowhere else.** Because storage wrote the local numbers into a UTC field, printing that field gave back the local numbers. So the reminder text could look right while the stored instant was wrong by four hours in summer and five hours in winter. Anything that acts on the stored instant itself, such as send timing, is acting on the wrong moment, and that error changes by one hour when the clocks change.

4. **The calendar conversion itself is the correct half.** `calendar_time` converts a stored UTC instant to `America/Toronto`, which is right for genuinely UTC data. The changelog entry for 2026-10-20, fixing the calendar to render UTC values in clinic time, is consistent with that. But for a booking entered through the faulty storage path, the calendar would show `04:00` in winter and `05:00` in summer for a 09:00 entry. So a calendar that looked right is not proof that the stored data is right. It suggests at least some rows the staff looked at were not created the same way, or were checked in a way that hid the fault. Either way, the stored values cannot be trusted until they are audited by source.

5. **The test hid all of this.** The only test asserted the summer calendar time was `05:00` for a `09:00` booking, and then added `or True`. That assertion passes no matter what the code returns. It even recorded the wrong answer, `05:00`, as the expected one.

One limit worth stating plainly: the fixture contains no reminder scheduler, so the exact send-time behaviour in production cannot be proven from these files. The stored-instant error and the reminder-text error are proven from the code. Both are fixed below.

## The fix

### Booking storage: attach the clinic zone, then convert

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")

def store_appointment(local_text):
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    candidates = []
    for fold in (0, 1):
        candidate = naive.replace(tzinfo=CLINIC_TZ, fold=fold)
        round_trip = candidate.astimezone(timezone.utc).astimezone(CLINIC_TZ)
        if round_trip.replace(tzinfo=None) == naive:
            candidates.append(candidate)
    if not candidates:
        raise ValueError(
            f"{local_text} does not exist in America/Toronto "
            "(spring clock change); choose a real clinic time."
        )
    if len({c.utcoffset() for c in candidates}) > 1:
        raise ValueError(
            f"{local_text} happens twice in America/Toronto "
            "(autumn clock change); record which occurrence was booked."
        )
    return candidates[0].astimezone(timezone.utc).isoformat()
```

No offset is hard-coded. `ZoneInfo("America/Toronto")` carries the daylight-saving rules, so the same 09:00 entry converts to 13:00 UTC in summer and 14:00 UTC in winter without anyone editing a number twice a year. Times that never happen on the spring clock-change night, such as 02:30 on 2026-03-08, and times that happen twice on the autumn night, such as 01:30 on 2026-11-01, are rejected instead of being guessed. Clinics are unlikely to book at those hours, and a clear rejection at the front desk is safer than a silent one-hour error.

### Reminder: convert to clinic time before printing

```python
from datetime import datetime
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")

def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored).astimezone(CLINIC_TZ)
    return (
        f"Hi {patient}, your appointment is on "
        f"{dt.strftime('%Y-%m-%d')} at {dt.strftime('%H:%M %Z')}."
    )
```

The reminder now shows the date and the zone abbreviation, for example `2026-11-02 at 09:00 EST`. That makes any future mismatch visible to staff and patients instead of hiding behind a bare time.

### Deploy both changes together

This point matters. Fixing storage alone makes the old reminder print `13:00` or `14:00` for a 09:00 appointment. Fixing the reminder alone makes it print `05:00` or `04:00` for appointments already stored through the faulty path. The two changes, plus the data conversion below, go out as one release.

## Existing appointments

Appointments already stored through the faulty path hold Toronto wall-clock numbers labelled as UTC. For those rows only, the correction is to read the numbers back as Toronto time and convert properly:

```python
corrected = (
    datetime.fromisoformat(stored)
    .replace(tzinfo=None)
    .replace(tzinfo=ZoneInfo("America/Toronto"))
    .astimezone(timezone.utc)
    .isoformat()
)
```

Run it in this order:

1. Back up the appointment data first.
2. Identify which rows were created through the faulty `store_appointment` path. Do not blanket-convert every row. Rows that are already true UTC would be broken by this conversion, and the calendar looking right for some rows is a warning that the data may be mixed.
3. Dry-run the conversion and print old value, new value, calendar time, and reminder text side by side for a sample from both clinics, covering summer dates, winter dates, and dates either side of the clock change.
4. Apply the conversion to the identified rows, then re-check the same sample. The calendar time and the reminder time must both read as the time the front desk originally entered.
5. For upcoming appointments at both clinics, send a corrected reminder after the release. Until the release is live, keep using the phone workaround for imminent appointments. Per the owner facts supplied, no payments were lost, so this is a communications and data fix, not a billing one.

## How we know it will not happen again at the next clock change

The old test with `or True` is deleted. It is replaced with five tests that pin the exact stored UTC value, the calendar time, and the reminder text on both sides of both clock changes. All five pass:

```text
Ran 5 tests in 0.008s
OK
```

The cases covered:

| Front desk entry (Toronto) | Stored value (UTC) | Calendar | Reminder |
|---|---|---|---|
| 2026-03-07 09:00, before spring change | 2026-03-07T14:00:00+00:00 | 2026-03-07 09:00 | 09:00 EST |
| 2026-03-09 09:00, after spring change | 2026-03-09T13:00:00+00:00 | 2026-03-09 09:00 | 09:00 EDT |
| 2026-07-10 09:00, summer | 2026-07-10T13:00:00+00:00 | 2026-07-10 09:00 | 09:00 EDT |
| 2026-10-31 09:00, before autumn change | 2026-10-31T13:00:00+00:00 | 2026-10-31 09:00 | 09:00 EDT |
| 2026-11-02 09:00, after autumn change | 2026-11-02T14:00:00+00:00 | 2026-11-02 09:00 | 09:00 EST |
| 2026-01-15 09:00, winter | 2026-01-15T14:00:00+00:00 | 2026-01-15 09:00 | 09:00 EST |

The stored UTC hour moves by one hour across each clock change, which is correct. The time the patient and the front desk see stays at 09:00, which is the point. The repeated-hour and skipped-hour cases on the clock-change nights are tested as rejections.

Three habits keep this closed:

1. These tests run on every change, not just before a clock change. A regression in either file fails the suite immediately, in any month.
2. No code path hard-codes UTC-4 or UTC-5 for Toronto. The named zone is the single source of the rules, and the system timezone database is kept up to date with normal platform updates.
3. Any new surface that shows an appointment time converts from the stored UTC instant to `America/Toronto` at display time, the same way the calendar and reminder now do, and gets a test on both sides of a clock change before it ships.

## Bottom line

Cause: local time was stored as if it were UTC, the reminder printed UTC as if it were local, the two errors masked each other in the reminder text, and the only test was written so it could not fail. The clock change did not create the fault. It changed the offset by one hour and exposed it.

Fix: store by converting from `America/Toronto` to UTC, display by converting back, ship both together, convert the affected existing rows once after a backed-up dry run, and resend corrected reminders for upcoming appointments at both clinics.

Proof: five tests covering summer, winter, both clock changes, and the repeated and skipped hours all pass, with the patient-facing time holding at the entered time in every case.
