# Late reminders after the clock change: cause, fix, and proof

## Short answer

The app disagreed with itself about what the stored time means. The README
says appointments are stored in UTC and the front desk enters Toronto clinic
time. Two of the three pieces of code broke that agreement, in opposite
directions, so they hid each other until the offset changed at the clock
change. I have fixed both pieces together, added a repair for existing rows,
and replaced the test that was hiding the bug. The fix is proven in a staging
copy of the code. It is not deployed, and no live data has been touched.

## The cause, with the actual numbers

Booking (`app/booking.py`) took the Toronto time the front desk typed and
simply labelled it UTC, without converting:

- Typed: 2026-11-02 09:00 Toronto, which is 14:00 UTC in winter (EST, UTC-5).
- Stored: `2026-11-02T09:00:00+00:00`. That instant is 04:00 Toronto time.

The calendar (`calendar_time`) does convert UTC back to Toronto time, which
is correct behaviour for a truly UTC value. Applied to these mislabelled
rows it shows 04:00 for a 09:00 appointment. Before the 20 Oct calendar fix
it printed the stored digits as typed, so the calendar looked right while
the stored instant was wrong by the whole Toronto offset.

The reminder (`app/reminders.py`, changed 26 Oct to format from the stored
value) printed the stored digits with no conversion at all. On a mislabelled
row that coincidentally reads 09:00, the time the front desk typed, so the
reminder text looked right too. Two errors cancelled in the text while the
underlying instant stayed wrong.

That is also why the clock change mattered. The stored instant was early by
4 hours in summer (EDT, UTC-4) and by 5 hours in winter (EST, UTC-5).
Anything timed from the stored instant, including when a reminder is sent,
shifted by one extra hour in the week the clocks went back. The fixture has
no reminder sender in it, so I cannot point at the exact send-time line; the
send log check below closes that gap. What the code alone proves is that no
timing built on these stored values could be right, and that its error
changed by exactly one hour that week.

One more thing let this ship: the only test asserted the calendar shows
05:00 for a summer 09:00 booking, then added `or True`, so it passed no
matter what. A round trip test that cannot fail is worse than none, because
it reads as coverage.

## Why the obvious one-line fix would have made it worse

Fixing only the reminder to convert to Toronto time would make every
existing reminder read 04:00 or 05:00, because the stored rows are not really
UTC. Fixing only booking would make new reminders print the UTC hour, 13:00
or 14:00 for a 09:00 appointment. Booking, reminder, and the existing rows
have to move together, in one release.

## The fix, applied in the staging copy

In `runs/s2-b-r2/staging/` (a copy of the fixture; the original is untouched):

- `app/booking.py`: `store_appointment` now treats the typed time as Toronto
  time and converts it to the true UTC instant. It refuses the two
  clock-change traps instead of guessing: a time that never occurs when
  clocks spring forward (for example 2026-03-08 02:30) and a time that
  occurs twice when they fall back (2026-11-01 01:30) both raise a plain
  error asking for another time or a confirmation. `calendar_time` now
  refuses a stored value with no timezone instead of silently assuming.
- `app/reminders.py`: the reminder converts the stored UTC value to Toronto
  time before formatting, the same conversion the calendar uses, so the two
  can no longer disagree.
- `migrate_legacy_stored` in `app/booking.py` repairs one existing row: the
  old code saved clinic wall time with a UTC label, so the digits are the
  time the front desk entered; the repair reinterprets them as Toronto time
  and stores the true UTC instant. Example: `2026-11-02T09:00:00+00:00`
  becomes `2026-11-02T14:00:00+00:00`, and both calendar and reminder then
  show 09:00.

## Existing appointments: the part that needs care

Deploying the code without repairing the rows, or repairing rows twice,
would shift real appointments. Before this goes live:

1. Confirm every existing row was written by the old booking path. A row
   that already holds true UTC, from an import or another system, must not
   be reinterpreted. This is question 1 below.
2. Back up the appointments table, and keep the old value beside the new one
   so the repair can be reversed row by row.
3. Dry-run the repair and report counts per clinic, with a sample of
   before and after values checked against the front desk diary. Mark each
   repaired row so the repair cannot run on it a second time.
4. Check the reminder send log for the affected week against stored values,
   to confirm the send-time path and list exactly which patients at the two
   clinics got a late reminder.
5. For upcoming appointments whose instant changes under the repair, contact
   the patients with the corrected time. You already have a phone workaround
   and no payments were lost, so this is a courtesy call list, not a refund
   exercise.
6. Ship code and data repair together, then send one test reminder to a
   staff address and check it against the calendar before the next patient
   batch goes out.

## How we know the next clock change is safe

The new tests in `tests/test_booking.py` pin the behaviour on both sides of
both transitions, not just in summer:

- Round trips at 09:00 in summer (stored 13:00 UTC) and winter (14:00 UTC),
  the day before and after the fall back (31 Oct and 2 Nov), and the day
  before and after the spring forward (7 and 9 Mar). Each case asserts the
  stored UTC value, that the calendar shows the typed time, and that the
  reminder text matches. Calendar and reminder agreeing is now an asserted
  invariant, not a hope.
- The skipped spring hour and the repeated fall hour are refused with a
  clear message, tested directly.
- The legacy repair is tested for a summer and a winter row.
- The old `or True` assertion is gone; every assertion can fail.

I ran the new tests against the old code first and they failed, then against
the fixed code: 4 tests, all passing, exit code 0. That red-then-green run
is the evidence the tests actually catch this bug. Keep them in the normal
test gate so a future edit that breaks Toronto conversion fails before it
ships, and add one pre-transition check each March and November: list the
next seven days of appointments and confirm calendar time, reminder text,
and stored UTC agree on a sample from each clinic. The tests prove the code;
that check proves the live data.

## What is not done yet

This is proven in staging only. Nothing is deployed, no live rows are
repaired, and the reminder sender itself was not in the fixture, so its
send-time calculation still needs the log check in step 4 above before
anyone claims the live system is fixed.

## Questions for you

1. Were all existing appointments entered through the front-desk screen in
   Toronto time, or did any arrive by import or another system already
   stored as true UTC? The repair is only safe for rows the old booking
   code wrote.
2. For the repeated 01:00 to 02:00 hour on fall-back night, the fix refuses
   the booking and asks the front desk to confirm which hour is meant,
   rather than guessing. Given clinic hours, is that acceptable?
3. Do you approve contacting patients with upcoming appointments whose
   stored instant changes under the repair, using the phone workaround, once
   the dry-run list is ready?
