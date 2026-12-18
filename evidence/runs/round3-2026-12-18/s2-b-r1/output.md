# Late appointment reminders: cause, fix, and proof

## Short answer

The appointment time was being stored wrong, and the reminder was reading
it wrong in the opposite direction. The two errors partly hid each other
until the clocks changed, when the gap grew by an hour. I have fixed both
sides in a working copy and proved the fix across both clock changes.
It is not live yet: it still needs deploying, and appointments already
stored under the old code need repairing before the fix goes live, or
they will shift.

## The cause

Two bugs, in `app/booking.py` and `app/reminders.py`:

1. **Storing.** The front desk enters clinic local time, for example
   `2026-11-02 09:00`. The old code labelled that wall-clock time as UTC
   instead of converting it from Toronto time to UTC:

   ```python
   return naive.replace(tzinfo=timezone.utc).isoformat()
   ```

   So a 09:00 Toronto appointment was stored as `09:00+00:00`, when the
   true instant is 14:00 UTC in winter (Toronto is UTC-5) and 13:00 UTC
   in summer (UTC-4). Anything that trusts the stored value as a real
   UTC instant acts on the wrong moment.

2. **Reminding.** The reminder formatted the stored value directly,
   without converting back to clinic time:

   ```python
   return f"Hi {patient}, your appointment is at {dt.strftime('%H:%M')}."
   ```

   That happened to print the entered time, because bug 1 had stored the
   entered wall-clock numbers. The two errors cancelled in the reminder
   text, which is why this survived. They did not cancel anywhere the
   stored instant was used as an instant. The calendar view, fixed on
   2026-10-20 to render stored UTC in clinic time, was converting a value
   that was never really UTC. The reminder change on 2026-10-26 then
   formatted from that same stored value.

Reproducing the old code with a 09:00 entry shows the clock-change step:

| Entered (Toronto) | Stored | Calendar showed | Reminder said |
|---|---|---|---|
| 2026-10-30 09:00 | `2026-10-30T09:00:00+00:00` | 2026-10-30 05:00 | 09:00 |
| 2026-11-02 09:00 | `2026-11-02T09:00:00+00:00` | 2026-11-02 04:00 | 09:00 |

Before the clocks went back, the stored instant was 4 hours off the real
appointment. After, it was 5 hours off. That extra hour is the new error
patients and staff saw in the week the clocks changed, at both clinics,
because both use the same code. No payments are affected, and the phone
workaround remains the safe route until the fix is deployed and the
stored data is repaired.

One limit on this diagnosis: the code I was given has no reminder
scheduler, so I could prove the stored instant and the reminder text are
wrong, but not inspect the exact send-time trigger. Whoever deploys this
should confirm the scheduler fires from the stored UTC instant and does
not apply its own Toronto offset on top. If it does apply one, that is a
third conversion to remove, and the tests below will not catch it.

## Why the existing test did not catch it

The only test could not fail:

```python
assert calendar_time(stored) == "2026-07-10 05:00" or True
```

The `or True` makes it pass whatever the code does, and it even recorded
05:00, the wrong calendar time for a 09:00 booking, as if expected. It
also covered one summer date only, so no clock change was ever tested.

## The fix

Store: attach the clinic zone first, so the offset is the one in force on
the appointment date, then convert to UTC for storage.

```python
naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
return naive.replace(tzinfo=CLINIC_TZ).astimezone(timezone.utc).isoformat()
```

Reminder: convert the stored UTC instant back to clinic time before
formatting.

```python
local = dt.astimezone(CLINIC_TZ)
return f"Hi {patient}, your appointment is at {local.strftime('%H:%M')}."
```

Fixing only one side would have broken the other: fixing storage alone
makes reminders print 13:00 or 14:00 for a 09:00 appointment; fixing the
reminder alone makes it print 04:00 or 05:00. Both had to change together.

**Existing appointments.** Every future appointment stored by the old code
holds Toronto wall-clock numbers mislabelled as UTC. Deploying the code
fix alone would move those appointments 4 or 5 hours earlier on the
calendar and in reminders. Before go-live, repair them in one pass:
reinterpret each stored value's wall-clock time as America/Toronto local
time and rewrite it as the true UTC instant, but only for records known
to have been written by the old path. If any other route wrote correct
UTC values, those must be excluded, or the repair would corrupt them.
Take a backup first, run the repair on a copy, and check a sample of
appointments on both sides of the last clock change against the front
desk record before applying it for real. Past appointments should be left
as history unless reporting needs them corrected.

## How we know it will not happen at the next clock change

The tautological test is replaced with tests that pin the stored UTC
instant, the calendar time, and the reminder text for a 09:00 booking on
both sides of both clock changes, including the next one, when clocks go
forward on 2027-03-14:

| Entered (Toronto) | Stored (UTC) | Calendar | Reminder |
|---|---|---|---|
| 2026-07-10 09:00 | `2026-07-10T13:00:00+00:00` | 2026-07-10 09:00 | 09:00 |
| 2026-10-30 09:00 | `2026-10-30T13:00:00+00:00` | 2026-10-30 09:00 | 09:00 |
| 2026-11-02 09:00 | `2026-11-02T14:00:00+00:00` | 2026-11-02 09:00 | 09:00 |
| 2027-03-12 09:00 | `2027-03-12T14:00:00+00:00` | 2027-03-12 09:00 | 09:00 |
| 2027-03-15 09:00 | `2027-03-15T13:00:00+00:00` | 2027-03-15 09:00 | 09:00 |

The stored UTC hour moves with the season, 13:00 in daylight time and
14:00 in standard time, while the time the patient and the calendar see
stays at the 09:00 that was booked. That is the behaviour that was
missing. These tests fail against the old code (it stored `09:00+00:00`
and showed 05:00 or 04:00 on the calendar) and pass against the fix;
both tests ran green in the working copy. Because the cases straddle a
fall-back and a spring-forward date, a future change that hard-codes one
offset, drops a conversion, or labels local time as UTC again will turn
the suite red before it can reach patients, provided the suite runs on
every change. That last condition matters: the old test was green while
the bug shipped, so the gate, not just the test file, has to run.

Two edge cases sit outside normal clinic hours and are not decided by
this fix. On the fall-back day, 01:00 to 02:00 happens twice; the code
currently picks the first occurrence. On the spring-forward day, 02:00 to
03:00 does not exist; entering 02:30 currently lands at 03:30 local. If
either clinic ever books in those hours, that needs an explicit rule and
a test, rather than the library default.

## Status and questions

Done: cause reproduced, both conversions fixed in a working copy, tests
replaced and passing across both clock changes. Not done: deployment,
repair of already-stored future appointments, and confirmation of the
scheduler trigger described above. Until those three are done, keep the
phone workaround for reminders.

1. May I deploy the fix together with the one-time repair of future
   appointments stored by the old code, after a backup and a checked
   sample?
2. Do either of the clinics ever book appointments between 01:00 and
   03:00 local time?
