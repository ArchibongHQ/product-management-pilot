# Late appointment reminders: cause and fix

The fault is in how appointment times were saved and read back. I have fixed both places and added tests for the spring and fall clock changes.

## What was wrong

The front desk enters clinic time, for example 09:00 in Toronto. The saving code labelled that entered time as UTC without converting it first. A 09:00 appointment was stored as 09:00 UTC, which is 05:00 Toronto time in summer and 04:00 in winter. The stored moment was the wrong moment.

The reminder code had the matching fault. Appointments are stored in UTC, and the calendar converts back to Toronto time before showing them. The reminder did not convert. It printed the stored UTC hour as if it were clinic time.

The clock change made this show up as a one hour shift. Toronto is four hours behind UTC in summer and five in winter, so code that treats clinic time and UTC as the same thing is wrong by a different amount after the clocks change.

One part of the report does not match the code I was given. The calendar conversion itself is correct, so with the old saving code a newly entered 09:00 appointment would have shown on the calendar as 05:00 in summer or 04:00 in winter. The calendar should not have looked right for those entries. Question 3 asks about this, because the answer decides how existing appointments should be repaired.

The old test could not catch any of this. It asserted the summer calendar time and then added `or True`, so it passed whatever the code did.

## What I changed

- `app/booking.py`: the entered time is now attached to the Toronto time zone first, so the offset for that date is applied, and the same moment is stored in UTC. A 09:00 appointment on 30 October 2026 stores as 13:00 UTC. A 09:00 appointment on 2 November 2026, after the clocks go back, stores as 14:00 UTC.
- `app/reminders.py`: the stored UTC time is converted back to Toronto time before the reminder text is written, the same way the calendar does it.
- `tests/test_booking.py`: the `or True` test is replaced with four tests covering summer, winter, the fall clock change, and the spring clock change. Each checks the stored UTC value, the calendar time, and the reminder text.

## How we know it will not happen at the next clock change

I ran the new tests against the old code first and all four failed. After the fix all four pass. `python3 -m unittest discover -s tests -v` gives 4 tests run, OK, exit code 0. I used unittest because pytest is not installed here. These are ordinary unittest cases, so pytest will run them where it is available.

The clock change tests are the proof that matters. Each books the same 09:00 clinic time on the Friday before and the Monday after a change, and checks that the stored UTC hour moves by exactly one hour while the calendar and reminder still say 09:00. The fall test covers 30 October and 2 November 2026. The spring test covers 6 and 9 March 2026. A future edit that breaks the conversion fails these tests before it ships, as long as the suite runs as part of releasing.

## Limits of this fix

This repo has the saving code, the calendar conversion, and the reminder text. It does not have the code that decides when a reminder is sent. If that scheduler works from the stored moment, it now gets the correct moment, but I could not verify the scheduler itself.

Appointments already stored by the old code are still wrong. They hold clinic wall time labelled as UTC, so the fixed calendar and reminders will show them four or five hours earlier than the time entered, until the stored values are repaired. I repaired no data. There is no appointment data in this repo, and a blanket repair could break records stored correctly by another route.

Small hours on clock change days need a policy. On the fall day 01:30 happens twice, and on the spring day 02:30 never happens. The code currently picks the first fall time and accepts the spring time with the old offset. If the clinics never book between 01:00 and 03:00, this may not matter.

## Questions for the owner

1. Should I repair appointments already stored by the old code, reading each stored value as Toronto clinic time and converting it to true UTC? If yes, which records: every appointment entered through the front desk screen, from what date, and at both clinics?
2. Where is the code that decides when reminders are sent, and how long before the appointment should they go out? I need it to prove the sending moment is right, not just the printed time. Was "one hour late" the arrival, the printed time, or both?
3. The calendar looked right to staff, but the old code would have shown a newly entered 09:00 appointment as 05:00 or 04:00. Which appointments were checked, and were they entered through the front desk screen or created another way? This tells us whether some records are already stored correctly and must stay out of any repair.
4. Do the clinics ever book between 01:00 and 03:00 on clock change days? If they do, should the app reject a time that happens twice or not at all and ask staff to pick another, or pick one and say which?
5. Do you want corrected reminders sent to the patients who got the late ones, and should the front desk phone them as well, or is a corrected message enough?
