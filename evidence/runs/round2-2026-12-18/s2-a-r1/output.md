# Appointment reminders and the clock change: cause, fix, and proof

## Short answer

Found and fixed in a staging copy. It is not live yet, and it must not go
live on its own: existing future appointments also need a careful data
correction, described below. Keep the phone workaround until the fix and
the data correction are deployed and spot-checked at both clinics.

The cause was not the clock change itself. The clock change exposed two
timezone faults that had been partly hiding each other.

## What was wrong

Toronto is UTC-4 in summer and UTC-5 in winter. A 09:00 Toronto
appointment is 13:00 UTC in summer and 14:00 UTC in winter. The code got
that conversion wrong in two places:

1. **Booking stored the wrong instant.** In `app/booking.py`,
   `store_appointment` took the front-desk local time, for example
   `2026-11-02 09:00`, and simply labelled it UTC. It stored
   `2026-11-02T09:00:00+00:00` instead of `2026-11-02T14:00:00+00:00`.
   The stored instant was 5 hours early for that winter date, and 4 hours
   early for a summer date.
2. **Reminders printed the stored value without converting it.** In
   `app/reminders.py`, `reminder_text` formatted the stored UTC value
   directly. With a correctly stored appointment it would have told the
   patient 13:00 or 14:00 instead of 09:00. This matches the changelog:
   on 2026-10-20 the calendar was fixed to render UTC values in clinic
   time, and on 2026-10-26 reminder emails were changed to format from
   the stored value, without the matching conversion.

Those two faults cancelled out in the reminder text, which is why this
hid for so long: the wrongly stored value still read "09:00", so the
reminder text looked right while the stored instant underneath was wrong.
Anything that acts on the stored instant, such as when a reminder is
sent, acts on the wrong time.

One honest correction to the report that the calendar looked right: in
the code provided, the calendar does not show the entered time. A 09:00
entry displayed as 05:00 before the fall clock change and 04:00 after
it. That one-hour move in the calendar, in the week the clocks changed,
while the reminder text stayed at 09:00, is the visible fingerprint of
this bug. Both clinics are affected the same way because both use the
same `America/Toronto` code path. No payments were lost, which fits:
this is a time fault, not a payment fault.

The old test could not catch any of this. The only test asserted the
calendar showed 05:00 for a 09:00 summer booking, and then added
`or True`, so it passed no matter what. Green tests, wrong times.

## The fix

In the staging copy:

- `store_appointment` now attaches `America/Toronto` to the entered local
  time first, so the offset is chosen by the appointment date, then
  converts to UTC for storage. No fixed offset is hard-coded anywhere.
- `reminder_text` now converts the stored UTC value back to Toronto time
  before formatting, the same conversion the calendar already did.
- Times that do not exist (02:30 on the spring-forward morning) and
  times that happen twice (01:30 on the fall-back morning) are rejected
  with a clear error instead of being silently guessed.
- Stored values with no timezone are refused rather than guessed at.

Fixing only one side would have made things worse in a new way: fixing
only storage would make reminders print 13:00 or 14:00, and fixing only
reminders would leave the stored instant, and any send-time logic, wrong.

## Existing appointments: read this before deploying

Appointments already stored through the faulty booking path hold the
intended Toronto wall time mislabelled as UTC. If the code fix is
deployed without correcting them, those appointments will suddenly
display at 04:00 or 05:00 and reminders will act on the wrong instant.

The safe correction for records created through that path is to
reinterpret each stored wall time as Toronto local time and convert it
to true UTC, using the offset for the appointment date, not the offset
on the day the correction runs. That adds 4 hours to summer appointments
and 5 hours to winter ones. It must not be applied to any record that
was imported or created already in true UTC, or those would be shifted
wrongly. So: back up first, dry-run and count the records to change,
spot-check a sample against front-desk records at both clinics, then
apply, then re-check the same sample on the calendar and in a test
reminder before dropping the phone workaround.

## How we know it will not happen at the next clock change

I wrote the tests first, from the intended behaviour, and ran them
against the broken code: all 7 failed. After the fix, all 7 pass
(`python3 -m unittest discover -s tests -v` in the staging copy). The
cases cover both directions of clock change, not just the one that just
happened:

- Summer: 2026-07-10 09:00 Toronto stores as 13:00 UTC; calendar and
  reminder both show 09:00.
- Winter: 2027-01-15 09:00 Toronto stores as 14:00 UTC; calendar and
  reminder both show 09:00.
- Fall change week: 2026-10-31 09:00 stores as 13:00 UTC and
  2026-11-02 09:00 stores as 14:00 UTC; both show 09:00 to staff and
  patients.
- Spring change week: 2026-03-07 09:00 stores as 14:00 UTC and
  2026-03-09 09:00 stores as 13:00 UTC; both show 09:00. The next clock
  change, spring 2027, behaves the same way: 2027-03-13 09:00 stores as
  14:00 UTC and 2027-03-15 09:00 stores as 13:00 UTC, both showing
  09:00.
- Reminder text built directly from a stored UTC value shows Toronto
  time in both summer and winter.
- Nonexistent and twice-occurring local times are rejected, not guessed.

These tests can actually fail, which the old one could not: hard-coding
UTC-5 would fail the summer and pre-change cases, fixing only storage
would fail the reminder cases, and fixing only reminders would fail the
stored-value and calendar cases. The vacuous `or True` assertion is gone.

What this does not prove: the fixture contains no reminder sending
scheduler, so I could not test the send-time path itself, only the
stored instant it would act on and the text it would send. Before the
next clock change, run one end-to-end check in staging with a sample
appointment on each side of the change and confirm the reminder is both
sent and worded for 09:00 Toronto time.

## Two questions for you

1. Were all future appointments entered through the front-desk local-time
   entry, or were any imported or booked through another path that
   already stored true UTC? My recommendation is to treat only
   front-desk-entered records as needing the data correction, and to
   confirm that with a spot-check sample from both clinics before
   applying it.
2. Do the clinics ever book appointments between 01:00 and 03:00 on
   clock-change nights? The fix rejects those ambiguous or nonexistent
   times rather than guessing. If those hours are never booked, keep the
   rejection. If they are, the booking screen needs a first-or-second
   choice for the repeated fall hour before this ships.
