# Late appointment reminders: cause, fix, and proof

## Short answer

The booking code mixed up clinic time and UTC (the universal time the
system stores appointments in). Toronto is 4 hours behind UTC in summer
(daylight time) and 5 hours behind in winter (standard time). Two errors
partly hid each other, and the gap between them stepped by one hour when
the clocks changed. Both errors are fixed in this copy of the code, and
7 tests now pin the behaviour on both sides of a clock change. The fix
is not deployed yet, and existing stored appointments need one decision
from you before release (question 2 below).

## Cause

1. **Storing was wrong** (`app/booking.py`). The front desk enters clinic
   local time, for example 09:00 on 2026-11-02. The code labelled that
   wall time as UTC instead of converting it. So it stored 09:00 UTC,
   when the real instant is 14:00 UTC in winter (13:00 UTC in summer).
   The stored instant was 5 hours early in winter and 4 hours early in
   summer. Anything scheduled from that stored instant fires at the
   wrong time, and the size of the error changes by one hour at each
   clock change.
2. **Reminder text was wrong** (`app/reminders.py`, changed 2026-10-26
   to format from the stored value). It printed the stored UTC hour
   directly instead of converting back to clinic time. For a correctly
   stored 09:00 Toronto appointment it would print 13:00 in summer and
   14:00 in winter.
3. **The calendar was right** (`calendar_time`, fixed 2026-10-20). It
   converts stored UTC to clinic time. That is why the calendar could
   look right for correctly stored appointments while reminders were
   wrong.
4. **The only test could not fail.** It asserted the calendar showed
   05:00 for a 09:00 booking, followed by `or True`, so it passed no
   matter what. It was also asserting the buggy output.

One honest mismatch: the code above produces a 4 to 5 hour error with a
1 hour step at the clock change, not a clean "one hour late" on its own,
and bookings made through the buggy storing code would also have shown
wrong on the calendar (04:00 or 05:00 for a 09:00 booking). So either
the appointments in question were stored correctly by another route and
only the reminder text was wrong, or there is a sending scheduler
outside this code that also uses time zones. The fix below makes this
code correct either way for new bookings, but questions 1 and 2 need
your answers before release so we fix the real data and any scheduler
too, not just this code.

## Fix applied

- `app/booking.py`: entered local time is now attached to the
  `America/Toronto` time zone first, then converted to UTC for storage.
  No fixed hour offset is used anywhere; the offset is worked out from
  the date, so it is 4 hours in daylight time and 5 in standard time
  automatically. Times that never happen (02:30 on the spring clock
  change day) or happen twice (01:30 on the autumn day) are rejected
  with a clear error instead of being silently stored as a guessed
  instant.
- `app/reminders.py`: reminder text now converts the stored UTC value
  to clinic time before printing, using the same single clinic time
  zone definition as the booking code.
- `tests/test_booking.py`: the vacuous test was replaced with 7 real
  tests (see below). They run with the standard library test runner,
  since pytest is not installed in this environment.

## How we know it will not happen again at the next clock change

The tests check the exact stored UTC instant, the calendar display, and
the reminder text together, on both sides of clock changes, not just
that a time "looks right":

- Summer: 09:00 on 2026-07-10 stores as 13:00 UTC and displays 09:00.
- Winter: 09:00 on 2026-11-02 stores as 14:00 UTC and displays 09:00.
- Autumn change 2026 (clocks back on 2026-11-01): 09:00 on 2026-10-31
  stores as 13:00 UTC, 09:00 on 2026-11-02 as 14:00 UTC, and both
  display and remind as 09:00.
- Next clock change, spring 2027 (clocks forward on 2027-03-14): 09:00
  on 2027-03-13 stores as 14:00 UTC, 09:00 on 2027-03-15 as 13:00 UTC,
  and both display and remind as 09:00.
- Reminder conversion is also tested on its own against correctly
  stored UTC values in both halves of the year.
- Skipped and repeated wall times on clock change days are rejected.

Result: `python3 -m unittest discover -s tests -v` ran 7 tests, all
passed. Because no fixed offset remains in the code and the offset comes
from the named time zone for each appointment date, the spring change
needs no manual adjustment; the 2027 test above is the direct proof.

What this does not yet cover: appointments already stored by the old
code, and any reminder sending scheduler outside this code. If old rows
were stored by the buggy code, they are mislabelled and must be
converted once (by 4 or 5 hours depending on each date) as part of
release; if they were stored correctly elsewhere, they must not be
touched. Guessing wrong here would move real appointments, so this
waits on question 2.

## Questions for the owner

1. What exactly did patients see: the time printed in the reminder was
   wrong, the reminder arrived late, or both? Can you share one real
   example with the appointment date, the correct time, and what the
   patient received?
2. How were existing appointments stored: all through this booking code,
   or also through another system or import? This decides whether stored
   rows need a one-time conversion before release, and we should check a
   few known appointments against the database before deciding.
3. Is there a separate scheduler that decides when reminders are sent,
   outside this code? If so, where does it run and what time zone does
   it use? It needs the same check, since this code only formats the
   reminder text.
4. Are both clinics in the Toronto time zone, and do either of them
   book appointments between 01:00 and 03:00? The fix rejects skipped
   and repeated times in that window; if you book then, we need your
   rule for which occurrence a repeated time means.
5. How many patients were affected, and were any payments, bookings, or
   appointments lost or missed because of it?
6. Do you want affected patients contacted with a correction or apology,
   and is there a phone workaround in place that should stay until the
   fix is live?
7. Who approves deploying this fix, and is there a preferred release
   window so the data check in question 2 and the deploy happen
   together?
