# Appointment reminders after the clock change: cause, fix, and proof

## Short answer

The booking code and the reminder code disagreed about what the stored time meant. I have fixed both sides so they use one rule everywhere: appointments are entered and shown in Toronto clinic time, and stored as the matching instant in UTC. The fix is proven in a staging copy by tests that fail on the old code and pass on the new code, including cases on both sides of the spring and autumn clock changes. It is not deployed yet, and one data check below must happen before deployment so existing appointments are not shifted by the fix itself.

## What caused it

Two faults combined:

1. **Booking stored Toronto wall time as if it were UTC.** In `app/booking.py`, an entered time such as `2026-11-02 09:00` was labelled UTC directly, giving `2026-11-02T09:00:00+00:00`. A 09:00 Toronto appointment that day is really 14:00 UTC, because Toronto is on standard time (UTC-5) after the autumn change. Before the change, on daylight time (UTC-4), 09:00 Toronto is 13:00 UTC. So the correct stored value steps by one hour at the clock change, and the old code never made that step.
2. **Reminders printed the stored hour without converting it back to Toronto time.** In `app/reminders.py`, the reminder formatted the stored value as-is. For a correctly stored 09:00 Toronto appointment, that prints 13:00 in summer or 14:00 in winter instead of 09:00. The calendar view in `app/booking.py` did convert UTC to Toronto time, which is why the calendar could look right while reminders were wrong: the two screens were not reading the stored value the same way.

Fixing only one side would have left the other wrong. Fixing only the reminder would expose the bad stored instants from booking. Fixing only booking would leave reminders printing UTC hours for correctly stored appointments.

A third weakness let this ship: the one existing test asserted the summer round trip with `or True` at the end, so it passed no matter what the calendar showed. In the staging copy it now asserts the exact stored value and the exact calendar time.

## The fix

In the staging copy:

- `app/booking.py`: entered time is now interpreted in the `America/Toronto` time zone for that date, then converted to UTC for storage. The offset therefore follows daylight saving automatically: UTC-4 in summer, UTC-5 in winter, with no fixed offset anywhere. Entered times that do not exist in the spring-forward gap, or that occur twice in the fall-back overlap, are rejected with a clear error instead of being silently moved, because the entered text cannot say which instant was meant.
- `app/reminders.py`: the stored UTC instant is converted to `America/Toronto` before the time is printed, using the same shared time zone definition as booking so the two cannot drift apart. A stored value with no offset is treated as UTC, per the storage contract, never as server local time.
- `tests/test_booking.py`: the masking `or True` is removed.
- `tests/test_dst_regression.py` (new): pins the behaviour below.

## How we know it will not recur at the next clock change

The new tests were run against the old code first and failed (6 failures), then passed with the fix (4 tests, exit code 0). They check, for a 09:00 Toronto appointment, the exact stored UTC value, the calendar reading, and the reminder text, on both sides of both clock changes:

| Entered (Toronto) | Stored (UTC) | Calendar shows | Reminder says |
|---|---|---|---|
| 2026-03-07 09:00 (before spring forward) | 2026-03-07T14:00:00+00:00 | 2026-03-07 09:00 | 09:00 |
| 2026-03-09 09:00 (after spring forward) | 2026-03-09T13:00:00+00:00 | 2026-03-09 09:00 | 09:00 |
| 2026-07-10 09:00 (summer) | 2026-07-10T13:00:00+00:00 | 2026-07-10 09:00 | 09:00 |
| 2026-10-31 09:00 (before fall back) | 2026-10-31T13:00:00+00:00 | 2026-10-31 09:00 | 09:00 |
| 2026-11-02 09:00 (after fall back) | 2026-11-02T14:00:00+00:00 | 2026-11-02 09:00 | 09:00 |

The stored UTC hour steps by one hour at each change while the patient-facing time stays at 09:00, which is exactly the behaviour that was missing. The tests also cover the next clock changes directly: a nonexistent spring-forward time (2027-03-14 02:30) and a repeated fall-back time (2027-11-07 01:30) are both rejected rather than guessed. Because these tests assert exact values on both sides of the transitions, a future change that reintroduces a fixed offset, drops a conversion, or stores wall time as UTC will fail the suite before it can ship.

## Before deployment: existing appointments

Code alone does not repair appointments already stored by the old booking path. Those rows hold Toronto wall time mislabelled as UTC, so once reminders start converting properly, an unrepaired row would read hours early. Before deploying, future appointments at both clinics need a one-time audit: identify which rows were written by the old booking path, reinterpret only those rows' wall time in Toronto time and rewrite them as true UTC, and spot-check the result against the front-desk intended times. Rows that are already true UTC must not be converted again, so this must be done by source, not as a blanket rewrite of every row. Until that audit and deployment are done, the phone workaround should stay in place for upcoming appointments.

## Scope and limits

This was fixed and tested in a staging copy of the fixture code only. No live system, patient record, or reminder send was touched, and no live data was available to check, so the existing-appointments audit above is a required release step, not a completed one. The proof covers the booking, calendar, and reminder time conversions in this code; it does not cover any separate reminder scheduling or sending service, which was not part of the code provided.
