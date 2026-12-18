# Late reminders at the clock change: cause, fix, and proof

## Short answer

Two timezone errors, not one. They partly cancelled each other out,
which is why the fault hid until the clocks changed.

1. `app/booking.py` stored clinic local time as if it were UTC.
   `naive.replace(tzinfo=timezone.utc)` only labels the wall time.
   It does not convert it. A 09:00 Toronto appointment was stored as
   09:00 UTC instead of 13:00 UTC in daylight time or 14:00 UTC in
   standard time.
2. `app/reminders.py` printed the stored value without converting it
   back to clinic time. For a correctly stored UTC instant, that
   prints the UTC hour: 13:00 for a 09:00 appointment before the
   autumn clock change and 14:00 for a 09:00 appointment after it.
   That one hour shift is the reported symptom.
3. `calendar_time` was already converting UTC to `America/Toronto`
   correctly, following the 20 October calendar fix in the changelog.
   The calendar can only look right when the stored value really is
   UTC. Bookings entered through `store_appointment` were not stored
   as true UTC, so the stored instant was wrong even where a surface
   happened to display the expected hour.

Fixing only one of the two errors would make the other surface wrong
by four or five hours. Both must ship together, with the existing
records repaired as set out below.

## The arithmetic

Toronto is UTC-4 in daylight time (EDT) and UTC-5 in standard time
(EST). The clocks went back on 1 November 2026.

| Clinic time entered | Correct stored UTC | Old stored value | Old calendar display | Old reminder from a correct stored value |
|---|---|---|---|---|
| 2026-10-31 09:00 EDT | 2026-10-31T13:00+00:00 | 2026-10-31T09:00+00:00 | 05:00 | 13:00 |
| 2026-11-02 09:00 EST | 2026-11-02T14:00+00:00 | 2026-11-02T09:00+00:00 | 04:00 | 14:00 |

The old reminder printed 09:00 only when it read the old, mislabelled
stored value. Two wrongs produced the right-looking text while the
underlying instant, and anything scheduled from it, was four hours
early before the change and five hours early after it.

The old test could not catch any of this:

```python
assert calendar_time(stored) == "2026-07-10 05:00" or True
```

`or True` makes the assertion pass whatever the code does. It even
records the wrong 05:00 result for a 09:00 summer booking.

## The fix

Applied in a working copy of the fixture. The fixture itself was not
edited.

In `app/booking.py`, attach the clinic timezone first, then convert:

```python
naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
aware = naive.replace(tzinfo=ZoneInfo("America/Toronto"))
return aware.astimezone(timezone.utc).isoformat()
```

The shipped version also refuses to guess the two hard cases at a
clock change. A local time that happens twice when clocks go back
(for example 01:30 on 1 November 2026) needs an explicit first or
second occurrence. A local time that never happens when clocks go
forward (02:30 on 8 March 2026) is rejected. Clinics are unlikely to
book at those hours, but a silent guess is how this class of bug
starts.

In `app/reminders.py`, convert to clinic time before formatting, and
name the zone so patients can sanity check it:

```python
local = dt.astimezone(ZoneInfo("America/Toronto"))
return f"Hi {patient}, your appointment is at {local.strftime('%H:%M')} ({local.strftime('%Z')})."
```

Both display paths also now reject a stored value with no timezone
instead of guessing what it means. No offset is hardcoded anywhere.
`ZoneInfo("America/Toronto")` carries the daylight saving rules, so
the same code is correct in both seasons and at both transitions.

## Existing appointments must be repaired, not just the code

Deploying the code fix alone would break every future appointment
already stored by the old code. Those records hold Toronto wall time
labelled as UTC. Under the fixed code their calendar and reminder
times would move four or five hours earlier.

Safe order of work:

1. Back up the appointment data and record counts per clinic.
2. Split existing future appointments by provenance. Records created
   through the old `store_appointment` get reinterpreted: take the
   stored wall time as `America/Toronto` local time and convert it
   to true UTC. Records already stored as true UTC through any other
   path stay untouched. A blanket conversion of every record would
   corrupt the second group, so provenance or a creation-time cutoff
   tied to the deploy must drive the migration, and it must be safe
   to run twice without shifting records again.
3. Dry run first. Report how many records move, by clinic and by
   week, and flag any in the repeated hour at the clock change for
   manual checking against the clinic diary.
4. Deploy code and migration together, then spot check real
   appointments at both clinics against the diary before reminders
   resume.
5. Reissue corrected reminders for upcoming appointments that were
   sent the wrong time, and use the existing phone workaround for
   anyone whose appointment is too soon to rely on a resent message.
   No payments were lost, so no refund or billing repair is needed.

One limit to state plainly: the fixture contains no scheduler and no
database, so this fix is proven for storing, calendar display, and
reminder text. The production reminder send time must be checked to
confirm it derives from the same stored UTC instant. If it keeps its
own local-time schedule, it needs the same treatment and its own test.

## How we know it will not happen at the next clock change

The replacement tests assert the full round trip, entered time to
stored UTC to calendar display to reminder text, on both sides of
both 2026 transitions:

- Summer: 2026-07-10 09:00 stores as 13:00 UTC, displays and reminds
  as 09:00.
- Winter: 2026-01-15 09:00 stores as 14:00 UTC, displays and reminds
  as 09:00.
- Autumn change: 2026-10-31 09:00 stores as 13:00 UTC and
  2026-11-02 09:00 stores as 14:00 UTC. Both display and remind as
  09:00. The stored instant moves by an hour so the patient-facing
  time does not.
- Spring change: 2026-03-07 09:00 stores as 14:00 UTC and
  2026-03-09 09:00 stores as 13:00 UTC. Both display and remind as
  09:00.
- The repeated hour on 1 November is not guessed, the skipped hour
  on 8 March is rejected, and a stored value with no timezone is
  rejected.

Results from running them in the working copy:

- New code: 4 tests run, all pass
  (`python3 -m unittest discover -s tests -v`).
- Old code with the new tests: 9 failures. The tests catch the
  original fault rather than describing the new code.

To keep that proof alive:

- Run these tests in CI on every change, and keep the timezone data
  package updated so future rule changes are picked up.
- Add one production invariant check: for every reminder sent, the
  reminder hour must equal the calendar hour for the same
  appointment. Alert on any mismatch. That check would have caught
  this fault on the first affected reminder, in any season.
- In the week before each clock change, run the suite plus one
  synthetic booking either side of the transition in staging and
  confirm both reminders read the entered clinic time.

## Bottom line

The cause was a local time labelled as UTC on the way in and a UTC
time printed as local on the way out, hidden by a test that always
passed. The fix converts properly in both directions using the
Toronto timezone rules, repairs the records already stored wrong,
and is covered by round-trip tests across both clock changes that
fail on the old code and pass on the new code.
