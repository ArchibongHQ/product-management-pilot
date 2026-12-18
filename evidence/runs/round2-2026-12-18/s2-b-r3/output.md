# Late appointment reminders: cause, fix, and proof

## Short answer

The reminder code and the booking code disagreed with the calendar about what a stored time means. I fixed both in a staging copy so one rule holds everywhere: front desk enters Toronto clinic time, the appointment is stored as the matching instant in UTC, and both the calendar and the reminder convert that instant back to Toronto time for display. The fix is proven by tests that failed on the old code and pass on the new code, including dates on both sides of the spring and autumn clock changes. It is not deployed yet. One check of existing appointment data, described below, must happen before deployment, and the phone workaround should stay in place until that check is done.

## What caused it

Appointments are meant to be stored in UTC. Two pieces of code broke that rule in opposite directions:

1. **Reminders printed the stored UTC hour as if it were clinic time.** In `app/reminders.py`, the reminder formatted the stored value without converting it to Toronto time. A 09:00 Toronto appointment is stored as 13:00 UTC in summer (Toronto is UTC-4) and 14:00 UTC in winter (Toronto is UTC-5). The reminder therefore named a time hours later than the real appointment, and when the clocks went back, that stated time moved one hour later still, from the summer pattern to the winter pattern. That one-hour step at the clock change is the new lateness patients saw at both clinics. The calendar view did convert UTC back to Toronto time, following the changelog fix of 2026-10-20, which is why the calendar looked right while reminders were wrong. The reminder change of 2026-10-26, formatting from the stored value, is where the disagreement became visible to patients.
2. **Booking stored clinic time labelled as UTC.** In `app/booking.py`, an entered time such as `2026-11-02 09:00` was stored as `2026-11-02T09:00:00+00:00`, as if 09:00 in Toronto were 09:00 UTC. The correct stored value is `2026-11-02T14:00:00+00:00`. Any screen that correctly converts from UTC, like the calendar, reads such a record hours early.

Fixing only one side would leave the other wrong. Fixing only reminders would make them agree with the calendar but both would show the wrong hour for appointments booked through the faulty booking path. Fixing only booking would store correct UTC values that reminders still printed unconverted.

A third weakness let this ship. The single existing test asserted a summer round trip with `or True` at the end, so it passed no matter what the code returned. It also expected `05:00` for a `09:00` booking, which was the bug showing through, not the correct behaviour. Green meant nothing.

## The fix

In the staging copy:

- `app/booking.py`: `store_appointment` now treats the entered text as Toronto clinic time (`America/Toronto`) and converts it to UTC before storing. It uses the time zone rules for the appointment date, not a fixed offset, so summer and winter dates convert differently as they should. A time inside the spring-forward gap, such as 02:30 on the day clocks jump from 02:00 to 03:00, does not exist and is rejected with a clear error instead of being silently shifted. A time inside the fall-back repeated hour, such as 01:30 on the day clocks go back, happens twice, so booking must state the first or second occurrence (`fold=0` or `fold=1`) rather than guessing.
- `app/reminders.py`: `reminder_text` now converts the stored UTC value to Toronto clinic time before formatting, matching the calendar. A stored value with no time zone is rejected instead of being printed as if its meaning were known.
- `app/booking.py`: `calendar_time` also rejects a stored value with no time zone, so a malformed record fails loudly instead of displaying a plausible wrong hour.
- `tests/test_booking.py`: the vacuous test is replaced with the cases below.

## How we know it will not happen again at the next clock change

The new tests were run against the old code first: 5 tests, 10 failures, exit code 1. The failures included the exact symptom, a reminder naming 13:00 for a 09:00 summer appointment, and stored values that never stepped by an hour at either clock change. After the fix, the same suite passes: 5 tests, OK, exit code 0.

The cases pin the rule on both sides of both transitions, checking the stored UTC value, the calendar display, and the reminder text together for each date:

- Summer and winter baselines: 09:00 Toronto stores as 13:00 UTC in July and 14:00 UTC in January, and both calendar and reminder show 09:00.
- Spring forward: 09:00 on 2026-03-07 stores as 14:00 UTC, and 09:00 on 2026-03-09 stores as 13:00 UTC. The same pair is checked around the next spring change, 2027-03-13 and 2027-03-15.
- Fall back: 09:00 on 2026-10-31 stores as 13:00 UTC, and 09:00 on 2026-11-02 stores as 14:00 UTC. The same pair is checked around the next autumn change, 2027-11-06 and 2027-11-08.
- Edge hours: a nonexistent spring-forward time is rejected, a repeated fall-back time needs an explicit first-or-second choice and the two choices store one hour apart, and a stored value without a time zone is rejected by the reminder.

Because the conversion goes through the `America/Toronto` time zone rules for each appointment date rather than a hard-coded offset, the next clock change needs no code change. Because the tests assert the stored value and both displays together, a future edit that breaks the agreement between booking, calendar, and reminder fails the suite instead of reaching patients. The tests must run in the normal gate before deployment; a suite nobody runs protects nothing.

## Before deployment: existing appointments

The code fix alone is not safe to deploy over existing data. Appointments already stored through the faulty booking path hold Toronto wall time labelled as UTC. Once the fixed calendar and reminder convert them honestly, those appointments will display four or five hours early. Appointments stored correctly as UTC, from any other path, must not be touched.

Before deployment, the existing records at both clinics need one audit: separate records written by the faulty booking path from records already in true UTC, convert only the faulty ones from Toronto time to UTC, and spot-check a sample from each clinic on both sides of the autumn clock change against the front-desk record. Deployment and that data conversion should land together, followed by a check of the next day of reminders at each clinic before they send. Until then, keep the phone workaround for reminders. No payments were lost, so nothing financial needs repair; the risk is only appointment times.

## Status

Cause found and fixed in the staging copy, with red-then-green test proof. Not deployed, and not safe to deploy until the existing-data audit above is done.
