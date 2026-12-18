# Late reminders after the clock change: cause, fix, and proof

## Short answer

This was not a one-hour daylight-saving offset that needs a one-hour patch. There are two timezone faults, and they partly cancel each other out, which is why the calendar and the reminders disagreed.

1. **Saving:** `app/booking.py` took the Toronto wall time typed by the front desk, for example `2026-11-02 09:00`, and labelled it as UTC instead of converting it. A 9:00 a.m. Toronto appointment in winter is 14:00 UTC, not 09:00 UTC.
2. **Reminders:** `app/reminders.py` printed the stored UTC value as if it were Toronto time, with no conversion back. The calendar does convert (that was the 2026-10-20 changelog fix), so the calendar can look right while the reminder shows UTC.

Toronto is UTC-4 in summer (EDT) and UTC-5 in winter (EST). When the clocks went back on 2026-11-01, the gap between UTC and Toronto grew by one hour, so a reminder that was already showing UTC became one hour later still. That matches your report: reminders got one hour worse in clock-change week, at both clinics, while the calendar looked right.

## What I reproduced before changing anything

For appointments already stored correctly in UTC, the old reminder code printed:

| True appointment (Toronto) | Stored (UTC) | Calendar showed | Reminder said |
|---|---|---|---|
| 2026-10-30 09:00 EDT | 13:00 UTC | 09:00 | 13:00 |
| 2026-11-02 09:00 EST | 14:00 UTC | 09:00 | 14:00 |

For appointments entered through the old `store_appointment`, the stored instant itself was wrong: `2026-11-02 09:00` was stored as `09:00 UTC`, so the calendar showed 04:00 and the reminder accidentally said 09:00, because the two faults cancelled. In summer the same entry showed 05:00 on the calendar. So depending on how each existing appointment was created, it may be stored correctly or stored 4 to 5 hours early as an instant. That distinction matters for the data clean-up below, and it is why adding or subtracting one hour anywhere would make some appointments worse.

The old test could not catch any of this. It asserted the summer round trip was `05:00` **or True**, so it passed no matter what the code did.

## The fix

I applied the fix in a working copy of the fixture and left the original untouched.

**Saving (`app/booking.py`)** now treats the entered text as Toronto local time, using `ZoneInfo("America/Toronto")` so the offset comes from the date itself, then converts to UTC for storage:

- `2026-10-30 09:00` Toronto stores as `2026-10-30T13:00:00+00:00` (EDT).
- `2026-11-02 09:00` Toronto stores as `2026-11-02T14:00:00+00:00` (EST).

It also refuses two edge cases instead of guessing: a time that never happens when clocks jump forward (for example 2026-03-08 02:30) is rejected so the front desk picks another time, and a time that happens twice when clocks go back (2026-11-01 01:30) must say which occurrence is meant, first (EDT, 05:30 UTC) or second (EST, 06:30 UTC).

**Reminders (`app/reminders.py`)** now convert the stored UTC value to Toronto time before formatting, and include the date and the EDT or EST label so a patient can sanity-check it:

> Hi Alex, your appointment is on 2026-11-02 at 09:00 EST.

**Both surfaces** now refuse a stored value with no timezone rather than silently guessing, so a future bad write fails loudly instead of sending a wrong reminder.

## Existing appointments: do not blanket-shift them

The code fix stops new damage. It does not repair rows already stored, and shifting every row by a fixed amount would corrupt the ones stored correctly. Safe order:

1. Back up the appointments table, then sample existing rows from both clinics against front-desk records, covering dates before and after the 2026-10-20 calendar change, the 2026-10-26 reminder change, and the 2026-11-01 clock change. This shows which rows were written by the faulty save path and which were already true UTC.
2. For rows proven to come from the faulty path, reinterpret the stored wall time as Toronto local time and convert it to UTC. Leave proven-correct rows untouched. Check any appointment in the repeated 01:00 to 01:59 hour on 2026-11-01 by hand, since the stored value alone cannot say which occurrence was meant.
3. Dry-run the clean-up first and report the count of rows changed per clinic, with a before and after sample, before applying it.
4. Until the fix is live and the first corrected reminder batch is checked against the calendar, keep the phone workaround for imminent appointments. No payments were lost, so there is no billing repair to make; prices in Canadian dollars are unaffected.

## How we know it will not happen at the next clock change

The replacement tests in `tests/test_booking.py` pin the behaviour on both sides of both transitions, and they run with the standard library (`python3 -m unittest discover -s tests`). All 6 tests pass. They cover:

- Summer and winter storage: 09:00 Toronto is 13:00 UTC in EDT and 14:00 UTC in EST.
- The 2026 fall change: 2026-10-30 stores as 13:00 UTC, 2026-11-02 as 14:00 UTC, and calendar and reminder both show 09:00.
- The 2026 spring change: 2026-03-06 stores as 14:00 UTC, 2026-03-09 as 13:00 UTC.
- The next two clock changes, in advance: 2027-03-12 and 2027-03-15 around the 2027-03-14 spring change, and 2027-11-05 and 2027-11-08 around the 2027-11-07 fall change. In each pair the stored UTC hour moves by one and the Toronto time the patient sees stays 09:00.
- The repeated fall-back hour, the skipped spring-forward hour, and refusal of timezone-free stored values.

Because the offset is derived from `America/Toronto` rules for each appointment date, not from a fixed number in the code, there is no seasonal constant left to go stale. As a live check after deployment, send test reminders for one appointment before and one after the next transition and confirm the reminder and calendar agree, then keep an eye on the first real batch that week.

## What I need from you

1. Can the front desks at both clinics confirm the intended times for a sample of existing appointments, so we can prove which stored rows came from the faulty save path before any data clean-up runs?
2. Do you approve sending corrected reminders to the patients at both clinics who received the late ones, once the sample check is done?
