# Appointment reminders one hour late: cause, fix, and proof

## Short answer

The app was saving Toronto appointment times as if they were UTC times, and the reminder was printing the saved value without converting it back to Toronto time. Those two mistakes partly hid each other. I have fixed both, together, in a staging copy of the code, and replaced the one existing test, which could never fail, with six tests that pin down the exact behaviour on both sides of both clock changes. All six pass.

The fix is not live yet, and appointments already saved the wrong way still need a one-time repair before the next reminders go out. Details and the two decisions I need from you are below. Until that repair is done and checked, keep using the phone workaround. No payments were lost, and nothing in this bug touches payments or prices.

## The cause

Toronto is 4 hours behind UTC in daylight time and 5 hours behind in standard time. So a 9:00 a.m. Toronto appointment is 13:00 UTC in summer and 14:00 UTC in winter. Storing appointments in UTC is the right design. The problem was how the conversion was done, in two places:

1. **Saving (`app/booking.py`).** When the front desk entered "2026-11-02 09:00", meaning 9:00 a.m. in Toronto, the code simply labelled that time as UTC instead of converting it. It saved `09:00 UTC`, which is 4:00 a.m. Toronto time that day. The saved moment was wrong by 4 hours in daylight time and 5 hours in standard time. When the clocks changed, the size of the error changed by exactly one hour, which is the one-hour shift your patients noticed.

2. **Reminders (`app/reminders.py`).** The reminder printed the saved UTC value directly, with no conversion back to Toronto time. Because the saved digits happened to match what the front desk typed, the printed time read "09:00" and looked correct, even though the underlying moment the system was counting down to was wrong. This is why the bug stayed hidden: the text looked right while the timing was off.

The calendar view (`calendar_time`) was the one part doing the conversion correctly: it converts the saved UTC value to Toronto time for display. That is also why fixing only one of the two broken places would make things worse, not better. If we fixed only the saving, reminders would start printing 13:00 or 14:00 for a 9:00 appointment. The two fixes have to ship in the same release.

One thing does not quite line up, and it matters for the data repair below. With the code as I found it, the calendar should have shown a 9:00 booking as 5:00 (daylight time) or 4:00 (standard time), because it honestly converts the wrongly saved value. If the calendar looked right at both clinics, then either those appointments were entered or corrected through some other path, or the calendar was checked against the reminder text rather than against what the front desk entered. I cannot tell which from the code alone, so the repair below starts with an audit rather than a blind rewrite of every appointment.

## The fix

In the staging copy:

- `store_appointment` now attaches the `America/Toronto` timezone to the entered local time first, then converts to UTC for storage. It uses the real Toronto timezone rules, not a fixed 4 or 5 hour offset, so it follows future clock changes automatically. It also refuses two edge cases instead of guessing: a time that never happens (2:30 a.m. on the spring-forward day) and a time that happens twice (1:30 a.m. on the fall-back day). The front desk gets a clear message to confirm with the patient. Clinics are unlikely to book those hours, but silently picking one is how this class of bug starts.
- `reminder_text` now converts the saved UTC value to Toronto time before formatting, so patients see clinic time.
- Both functions now refuse a saved value that has no timezone attached, rather than guessing which timezone it might be in.

## How we know it will not happen again at the next clock change

The old test asserted the calendar would show 05:00 for a 9:00 summer booking, and then ended with `or True`, so it passed no matter what the code did. That is how this shipped. I removed it and wrote six tests that check the exact saved UTC value, the calendar display, and the reminder text together:

- Summer: 9:00 Toronto on 2026-07-10 saves as 13:00 UTC; calendar and reminder both show 9:00.
- Winter: 9:00 Toronto on 2026-01-15 saves as 14:00 UTC; calendar and reminder both show 9:00.
- Fall-back weekend: 9:00 on 2026-10-31 saves as 13:00 UTC, and 9:00 on 2026-11-02 saves as 14:00 UTC. The saved value moves by an hour, the patient-facing time stays 9:00. This is the exact case that failed last week.
- Spring-forward weekend: 9:00 on 2026-03-07 saves as 14:00 UTC, and 9:00 on 2026-03-09 saves as 13:00 UTC, with the same 9:00 shown to patients.
- The nonexistent 2:30 a.m. and the twice-occurring 1:30 a.m. are both rejected with a clear message.

All six tests pass. Because the expected UTC values are written into the tests, any future change that reintroduces a fixed offset, drops a conversion, or breaks one side of a clock change will fail the test suite before it reaches patients, as long as the suite runs on every release. Two habits keep this true over time: keep the timezone database updated as part of normal system updates, since the code relies on it for Toronto's rules, and, as a cheap belt-and-braces check, book one test appointment on each side of the next clock change and confirm the calendar and reminder both show the entered time.

## Appointments already saved

Fixing the code does not fix appointments already in the system. For any appointment saved through the buggy path, the saved digits are the Toronto time the front desk entered, mislabelled as UTC. The repair is to read those digits as Toronto time and convert properly: a saved `2026-11-02T09:00:00+00:00` that meant 9:00 a.m. in Toronto becomes `2026-11-02T14:00:00+00:00`.

This must not be applied blindly to every row. Appointments entered another way, already corrected by staff, or saved after the fix goes live would be broken by the same repair. The safe order is:

1. Pause automated reminders, keep the phone workaround running.
2. Audit upcoming appointments at both clinics: list them with saved value, repaired value, and what the calendar shows, and spot-check against front-desk records. This also answers the calendar question above.
3. Back up, then repair only the confirmed affected upcoming appointments. Leave past appointments as they are, so the historical record is not rewritten, and flag any appointment in the 1:00 to 2:00 a.m. fall-back hour for a manual check.
4. Deploy the code fix and the data repair in the same window, verify a sample of appointments on the calendar and in reminder text, then resume reminders and re-send corrected reminders to patients whose appointments were repaired.

## What I need from you

1. Were all upcoming appointments at both clinics entered through the front-desk local-time entry, or were some imported, entered another way, or already corrected by staff? This decides how wide the repair can safely be.
2. Do you approve repairing the confirmed affected upcoming appointments and re-sending corrected reminders to those patients, once the audit list is ready for you to see?

Once you answer those, the remaining work is the audit, the repair, and one combined release. The code fix and its tests are done and passing in staging; they are not live until that release ships.
