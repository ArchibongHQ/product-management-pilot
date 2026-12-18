# Appointment reminder time fault: cause, fix, and proof

## Verdict

Fixed and tested in a copy of the supplied code. It is not live yet.
Deploying the code alone would break existing appointments, so the
release must pause reminder sends, deploy both code fixes, repair
future appointments created through the faulty entry path, verify a
sample at both clinics, and then resume sends. Keep the phone
workaround for upcoming appointments until that check passes. No
payments were lost.

## Cause

Two timezone errors partly cancelled each other out.

1. `app/booking.py` took a Toronto wall time entered by the front
   desk and labelled it as UTC instead of converting it. A 09:00
   appointment on 2 November 2026 was stored as 09:00 UTC. The true
   stored value is 14:00 UTC, because Toronto is on EST (UTC-5) then.
   In summer the same entry was stored four hours early instead of
   five, because Toronto is on EDT (UTC-4).
2. `app/reminders.py` printed the stored value without converting it
   back to Toronto time. That made the reminder text read 09:00 by
   accident, even though it was attached to the wrong instant.
3. The calendar did convert stored UTC to Toronto time, so the same
   2 November appointment showed as 04:00. In summer it showed as
   05:00. The fall clock change therefore moved the displayed
   calendar time one hour earlier, from four hours early to five
   hours early, while the underlying error stayed larger than the
   one hour reported.

That last point matters. The supplied code does not reproduce a
reminder text that is exactly one hour late, or a calendar that looks
right. It reproduces a right-looking reminder time on a wrong stored
instant, plus a one-hour step at the clock change. If patients saw
text one hour late, a production send or scheduling path outside this
fixture, or an older deployed version, also needs checking in the
send logs before the incident is closed. The fixture has no scheduler
code, so arrival time is unproven here.

The old test hid all of this. It asserted the wrong summer calendar
time, 05:00 for a 09:00 booking, and then added `or True`, so it
passed no matter what the code did.

## Fix made

- `store_appointment` now attaches `America/Toronto` to the entered
  wall time first, then converts to true UTC for storage.
- `reminder_text` now converts stored UTC back to Toronto time and
  prints the date, time, and EST or EDT label.
- `calendar_time` already converted correctly and now refuses a
  stored value with no timezone offset, as does the reminder path.
- A skipped spring time, such as 02:30 on 14 March 2027 in Toronto,
  is refused with a clear message instead of being silently moved.
- A repeated fall time, such as 01:30 on 1 November 2026, is refused
  unless the first (EDT) or second (EST) occurrence is chosen
  explicitly. Those are different instants, 05:30 and 06:30 UTC.
- Both halves must ship together. Fixing storage alone would make
  reminders print 13:00 or 14:00 for a 09:00 appointment. Fixing the
  reminder alone would make it print 05:00 or 04:00.

## Existing appointments

Future appointments entered through the faulty path hold Toronto wall
times mislabelled as UTC. For those rows only, repair means reading
the stored wall components as Toronto time and converting to true
UTC: stored 09:00 UTC on 2 November becomes 14:00 UTC, so calendar
and reminder both show 09:00 EST.

Do this as a guarded one-time repair, not a blanket shift:

1. Pause reminder sends and back up the appointments first.
2. Select only future rows proven to come from the faulty entry path.
   Rows from any correct source stay untouched.
3. Send repeated-hour and skipped-hour rows to manual review. Their
   intended instant cannot be inferred safely.
4. Deploy both code fixes, run the repair, and record the original
   and repaired value for every changed row.
5. Check a sample appointment at each clinic in the calendar and in
   a test reminder before resuming sends.

If row provenance cannot separate faulty rows from correct rows, stop
the repair and reconcile upcoming appointments by phone first. A
blanket shift would corrupt correct bookings.

## How we know the next clock change is covered

Seven behaviour tests replaced the old always-passing test. All seven
failed against the supplied code and all seven pass after the fix:

- Summer booking: 09:00 Toronto stores as 13:00 UTC, calendar shows
  09:00, reminder shows 09:00 EDT.
- Winter booking: 09:00 Toronto stores as 14:00 UTC, calendar shows
  09:00, reminder shows 09:00 EST.
- Fall change: 09:00 on 31 October 2026 stores as 13:00 UTC and
  09:00 on 1 November stores as 14:00 UTC. The patient-facing time
  stays 09:00.
- Spring change: 09:00 on 13 March 2027 stores as 14:00 UTC and
  09:00 on 15 March stores as 13:00 UTC. The patient-facing time
  stays 09:00.
- Repeated fall hour needs an explicit first or second choice.
- Skipped spring hour is refused.
- A reminder built directly from true UTC converts to clinic time.

Command run in the fixed copy: `python3 -m unittest tests.test_booking -v`
Result: 7 tests ran, all passed. Before the fix, the same 7 tests
failed, so the suite can go red on this defect class.

To keep that proof alive, run these tests on every change, and before
each clock change create one sample booking for the week after the
change and compare stored UTC, calendar time, and reminder text. Any
mismatch should block reminder sends for that week until reviewed.

## Limits

This proves the supplied booking, calendar, and reminder-text paths
in a local copy. It does not prove production data, the deployed
version, or the send scheduler, none of which were in the fixture.
Those checks are in the release steps above and must pass before this
is called live or closed.

---

Assumptions applied: front-desk entry is always Toronto wall time for
both clinics; stored values are meant to be true UTC; refusing a
skipped or unchosen repeated time at entry is safer than guessing.
Voice source: plain profile, as no style guide or sample was supplied.
