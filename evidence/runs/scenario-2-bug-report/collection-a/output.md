# Late appointment reminders: cause, fix, and proof

Voice source: plain profile fallback, no owner sample or style guide was in the repo.

## Short answer

The code mixed up clinic time and UTC in two places, and the only test
could not fail. I fixed both places and replaced that test with nine
tests that cover both clock changes. All nine failed on the old code
for the cases then present (8 of 8 before the next-spring case was
added) and all nine pass now.

One part of the report does not match this code, and I have not
smoothed that over. It is set out under "What does not fit" below,
because it decides what must be checked in the live data before this
fix is deployed.

## Cause

Toronto is UTC-4 on daylight time and UTC-5 on standard time. The
one-hour step between those offsets is the clock change.

1. Storing was wrong. `store_appointment` in `app/booking.py` took the
   clinic wall time the front desk entered, for example
   `2026-11-02 09:00`, and labelled it as UTC without converting it.
   It stored `2026-11-02T09:00:00+00:00`. The instant that matches
   09:00 in Toronto that day is `2026-11-02T14:00:00+00:00`. In July
   the matching instant is 13:00 UTC, not 14:00 UTC, so no single
   fixed offset can repair this. The date decides the offset.
2. The reminder text was wrong in the opposite direction.
   `reminder_text` in `app/reminders.py` formatted the stored value
   as-is. Stored values are meant to be UTC (see `README.md`), so a
   correctly stored 09:00 Toronto appointment would be quoted to the
   patient as 13:00 in summer or 14:00 in winter.
3. The two errors partly hid each other. With the old storing, the
   reminder printed the entered wall time by accident, because the
   stored value was the wall time wearing a UTC label. Fixing only
   one of the two places would have broken the other, so both had to
   change together.
4. The calendar was the honest one. `calendar_time` already converted
   the stored UTC instant back to Toronto time (the changelog entry
   of 2026-10-20). Against the wrongly stored values, a 09:00 booking
   shows as 05:00 on daylight time and 04:00 on standard time. That
   05:00 to 04:00 step across the fall change is the one-hour shift
   in this code.
5. Nothing caught it. The single test asserted the calendar showed
   `05:00` for a 09:00 summer booking, then added `or True`, so it
   passed whatever the code did. A test that cannot fail is
   decoration.

## What does not fit

You said the calendar looked right and reminders arrived one hour
late in clock-change week. This repo, on its own, does not produce
exactly that:

- With this code the calendar would not look right for a 09:00
  booking. It would show 05:00 before the fall change and 04:00
  after it.
- There is no reminder sending or scheduling code in this repo, only
  the reminder text. So I cannot show from this code why a reminder
  was sent an hour late, as opposed to quoting a wrong time.
- If live stored values are true UTC instants, which would make the
  calendar look right, the old reminder text would quote a time four
  or five hours later than the appointment, not one hour.

So either live data was created by a path that is not in this repo,
staff worked around the calendar by entering shifted times, or the
sending step lives elsewhere and carries its own offset. The fix
below is still the correct fix for the code that is here. But which
of those is true decides how existing appointments must be repaired,
so it needs one real affected example from you (question 1 below)
before anyone deploys or migrates.

## Fix

- `app/booking.py`: entered wall time is now read in the
  `America/Toronto` timezone rules for that date, then converted to
  the matching UTC instant for storage. No fixed offset is used
  anywhere.
- `app/booking.py`: a wall time that happens twice on the fall
  change day (for example `2026-11-01 01:30`) or not at all on the
  spring change day (for example `2026-03-08 02:30`) is refused with
  a clear error instead of being silently guessed. The front desk
  must pick a time that exists once, or confirm which occurrence is
  meant. If the clinics never book those hours, this never triggers
  in normal use.
- `app/booking.py`: a stored value with no timezone is refused
  instead of being read as the server's local time, which would move
  appointments by an amount that depends on where the server sits.
- `app/reminders.py`: the reminder now converts the stored UTC
  instant to clinic time before formatting, so the patient is quoted
  the clinic wall time in every season.
- `tests/test_booking.py`: the `or True` test is gone. Nine tests
  assert the stored UTC instant, the calendar time, and the reminder
  time together, so the three can never drift apart silently again.

Example after the fix: `2026-10-30 09:00` stores as
`2026-10-30T13:00:00+00:00`, and `2026-11-02 09:00` stores as
`2026-11-02T14:00:00+00:00`. The calendar and the reminder both say
09:00 on both days. The stored hour moves by one across the clock
change. The patient-facing hour does not. That is the whole point.

## Existing appointments: do not deploy the code alone

Appointments already stored through the old function are wall times
labelled as UTC. If the fixed code reads them as true UTC instants,
their calendar and reminder times will shift. Before or with
deployment, those records need a one-time repair: take each stored
wall time, read it as Toronto clinic time on that date, and store
the matching UTC instant. Records in the repeated or skipped hour,
and any records not created through the old function, must be
flagged for a clinic check instead of converted blindly.

I have not run that repair. There is no database in this repo, and
converting records that were already true UTC would corrupt them.
The safe order is: confirm record provenance (question 2), back up,
dry-run the repair and report counts per clinic, check a sample of
appointments either side of the clock change by hand with each
clinic, then apply. Until then, keep the phone workaround for
appointments near a clock change. No payments are involved, per
`owner-facts.md`.

## How we know it will not happen again at the next clock change

- Tests were written first and watched failing: 8 of 8 failed on the
  old code. After the fix, 9 of 9 pass with
  `python3 -m unittest discover -s tests -v`. No extra test
  dependency is needed.
- The cases pin both transitions, not just one season: fall 2026
  (2026-10-30, 2026-11-01, 2026-11-02), spring 2026 (2026-03-06,
  2026-03-08, 2026-03-09), plain summer, plain winter, and the next
  change after fall 2026, spring 2027 (2027-03-12 and 2027-03-15).
  In every case the stored UTC hour is the one that date requires
  (13:00 on daylight time, 14:00 on standard time) while the
  calendar and reminder stay at 09:00.
- The suite was proved able to fail. In a throwaway copy I replaced
  the Toronto timezone rules with a fixed UTC-4 offset, the classic
  half-fix that works all summer and breaks at the fall change.
  Seven of nine tests went red. The fixed offset is exactly the
  failure mode you reported, and it cannot pass this suite.
- The repeated hour, the skipped hour, and timezone-free stored
  values each have a refusal test, so the edge cases fail loudly at
  entry instead of quietly moving a patient.

Limits of this proof: it covers the code in this repo. It does not
cover the reminder sending step, which is not here, or the live
records, which need the repair above. If the sender computes its own
send time from the stored instant, it must be checked against a
stored value either side of a clock change before the next one.

## Questions for the owner

1. Can you give one affected appointment as recorded: the time the
   front desk entered, the stored value, what the calendar showed,
   the reminder text, and when it was sent? This settles why the
   calendar looked right when this code says it should not have.
2. Were all existing stored appointments created through
   `store_appointment`, or did any come from another path, an import,
   or a manual correction? The one-time repair is only safe for
   records the old function wrote, and I need the cutoff if it
   changed over time.
3. Where does the reminder sending step live, and how does it decide
   when to send? It is not in this repo, and it needs the same
   either-side-of-a-clock-change check.
4. Do either of the clinics ever book in the repeated fall hour or
   the skipped spring hour (roughly 01:00 to 03:00 on change days)?
   If yes, should the front desk be asked which occurrence is meant,
   rather than the booking being refused?
5. Who approves the one-time repair of existing appointments, and
   can each clinic hand-check a sample either side of the last clock
   change before it is applied?
