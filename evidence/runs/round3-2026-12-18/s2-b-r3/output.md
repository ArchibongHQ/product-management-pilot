# Late reminders after the clock change: cause, fix, and proof

## Short answer

The booking code stored the wrong instant, and the reminder code read it
back the wrong way. The two errors partly cancelled each other, which is
why this hid until the clocks changed. I fixed both sides together, in a
copy of the code, and proved the fix with tests that fail on the old code
and pass on the new code. Two steps remain before patients are protected:
deploying the fix, and repairing appointments already stored the wrong
way. Until both are done, keep the phone workaround in place at both
clinics.

## The cause

Appointments are meant to be stored in UTC, and the front desk enters
Toronto local time. The old storage code took that local time and simply
labelled it as UTC, without converting it:

- A 09:00 Toronto booking on 2026-11-02 was stored as
  `2026-11-02T09:00:00+00:00`.
- The correct stored value is `2026-11-02T14:00:00+00:00`, because
  Toronto is five hours behind UTC in winter (EST) and four hours behind
  in summer (EDT).

The readers then disagreed with each other:

- The calendar converted the stored value into Toronto time, as it
  should. Because the stored instant was wrong, it showed 05:00 for a
  09:00 summer booking and 04:00 for a 09:00 winter booking. That is
  exactly a one hour shift appearing at the clock change.
- The reminder formatted the stored value directly, with no conversion
  to Toronto time. That is also wrong, but it happened to print 09:00,
  the time the front desk typed, so the reminder text looked right while
  the stored instant behind it was wrong. Anything timed from that
  stored instant, such as when a reminder is sent, inherits the error.

The changelog fits this picture. The calendar was changed on 2026-10-20
to render stored UTC values in clinic time, and reminders were changed
on 2026-10-26 to format from the stored value. Each change looked
reasonable alone. Together with the mislabelled storage, they disagreed.

One honest mismatch: in the code I was given, the calendar is the
surface that shifts by an hour at the clock change, and the reminder
text stays at the typed time. That does not exactly match the report
that the calendar looked right and reminders arrived an hour late. The
stored instant is wrong either way, so the fix below stands, but before
deploying, whoever owns the reminder scheduler should confirm how send
times are calculated in production, because no scheduler code was in
the material provided. If production differs from this code, that path
needs the same check.

The old test could not catch any of this. It asserted the summer round
trip was `2026-07-10 05:00` and then added `or True`, which makes the
assertion pass no matter what. A test that cannot fail proves nothing.

## The fix

Both sides now honour one agreement: storage holds a true UTC instant,
and every surface converts to Toronto time before showing a time.

- `store_appointment` now interprets the entered time in
  `America/Toronto` first, then converts it to UTC for storage.
- `reminder_text` now converts the stored UTC instant to Toronto time
  before formatting, the same way the calendar already did.
- Fixing only one side would have broken the other. Correct storage
  with the old reminder would print 14:00 for a 09:00 winter booking.
  Correct reminder formatting with the old storage would print 04:00.
  They had to change together.
- Two edge cases at the clock changes themselves are now refused with a
  plain message instead of being silently stored wrong: a time that
  does not exist when clocks jump forward (for example 02:30 on
  2026-03-08), and a time that happens twice when clocks fall back
  (for example 01:30 on 2026-11-01). The booking screen needs to show
  that message to the front desk rather than fail silently.

## Existing appointments must be repaired

Deploying the code fix alone is not enough. Appointments already stored
hold Toronto wall time mislabelled as UTC, so after the fix the calendar
and reminders will read them four or five hours early. Before or
together with the deploy:

1. Back up the appointments table.
2. For each row written by the old code, reinterpret the stored wall
   time as Toronto local time and convert it to true UTC. Example: the
   legacy value `2026-11-02T09:00:00+00:00` becomes
   `2026-11-02T14:00:00+00:00`.
3. Only apply this to rows known to come from the old booking path. A
   row that was stored correctly by some other path would be corrupted
   by a blind conversion, so check row provenance first and dry-run the
   repair with counts per clinic before committing.
4. Flag any legacy row in the repeated fall-back hour for a phone check
   with the patient, since the stored value alone cannot say which of
   the two identical wall times was meant.
5. Spot-check a sample of repaired rows at both clinics against the
   front desk record before reminders resume from the repaired data.

No payments were lost, so this is a scheduling repair only. The phone
workaround covers patients until the deploy and repair are verified.

## How we know the next clock change is safe

I wrote the regression tests first and ran them against the old code:
5 tests, 8 failures, including the exact winter and summer cases above.
After the fix, the same suite passes in full, exit code 0.

The tests pin the behaviour on both sides of both 2026 Toronto clock
changes, not just one season:

| Entered (Toronto) | Stored (UTC) | Calendar | Reminder |
|---|---|---|---|
| 2026-03-06 09:00 | 2026-03-06T14:00:00+00:00 | 09:00 | 09:00 |
| 2026-03-09 09:00 | 2026-03-09T13:00:00+00:00 | 09:00 | 09:00 |
| 2026-10-30 09:00 | 2026-10-30T13:00:00+00:00 | 09:00 | 09:00 |
| 2026-11-02 09:00 | 2026-11-02T14:00:00+00:00 | 09:00 | 09:00 |

The stored UTC hour moves by one across each clock change, which is
correct, while the time the patient and the front desk see stays at
09:00. The nonexistent and repeated wall times above are also covered
by tests. The old `or True` assertion is gone, so the suite can fail
again if this regresses, and it belongs in the regular test run before
every deploy.

Two limits to this assurance, stated plainly. First, the proof covers
the booking, calendar, and reminder text code provided. The reminder
send scheduler was not in that code, so its timing still needs the
production check noted earlier. Second, the fix relies on the system
time zone database for `America/Toronto` staying current, which is
standard maintenance rather than a code change.

## Status

Fixed and proven in a working copy. Not yet deployed, and existing
appointments not yet repaired. The safe order is: confirm the scheduler
path, back up and dry-run the data repair, deploy the code and the
repair together, spot-check both clinics, then retire the phone
workaround.
