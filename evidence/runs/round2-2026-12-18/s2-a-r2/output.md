# Appointment reminders and the clock change: cause, fix, and proof

## Short answer

The app disagreed with itself about what a stored appointment time means.
That disagreement changed by one hour when Toronto clocks went back, which
is why the fault showed up that week at both clinics. I have patched a copy
of the supplied code and proved the patch with tests that fail on the old
code and pass on the new code. The patch is not deployed: no production
access or reminder scheduler was included in the files supplied, so I am not
claiming patients are fixed yet.

## The cause, traced through the code

Three pieces handled time three different ways:

1. **Booking** (`app/booking.py`): the front desk types clinic local time,
   for example `2026-11-02 09:00`. The code took that wall-clock time and
   simply labelled it UTC: `naive.replace(tzinfo=timezone.utc)`. It never
   converted Toronto time to UTC. A 09:00 Toronto appointment was stored as
   `09:00+00:00`, when the true UTC instant is `14:00+00:00` in winter and
   `13:00+00:00` in summer.
2. **Calendar** (`calendar_time`): converted the stored value from UTC back
   to `America/Toronto`. That is correct only if the stored value really is
   UTC. Fed the mislabelled value above, it showed 04:00 in winter and
   05:00 in summer for a 09:00 booking.
3. **Reminder** (`app/reminders.py`): formatted the stored value exactly as
   stored, with no conversion at all. Fed a true UTC value for a 09:00
   Toronto appointment, it told the patient 14:00 in winter and 13:00 in
   summer.

So no two surfaces agreed, and the size of the disagreement is the Toronto
UTC offset, which steps between four and five hours at each clock change.
The changelog fits: the calendar was changed on 2026-10-20 to render stored
values in clinic time, and reminder emails were changed on 2026-10-26 to
format from the stored value, just before the clocks went back on
2026-11-01. Each change was reasonable alone; together, on top of the
mislabelled storage, they made the surfaces disagree in a way that shifted
by an hour that week.

One honest limit: the supplied files contain no reminder scheduler, so the
exact one-hour-late send cannot be replayed from these files alone, and the
calendar in this code does not in fact show the entered time. The two faults
above are proven by running the code. Before deployment, the scheduler that
decides when to send must be checked to confirm it triggers from the stored
UTC instant minus the lead time, computed in UTC, and not from a fixed
offset or a local cron time. That check is listed below as owed, not assumed.

The old test hid all of this. It asserted the summer calendar time was
05:00 `or True`, so it passed no matter what the code did.

## The fix

One rule, applied everywhere: **store the true UTC instant; convert to
Toronto time only when a human reads it; never guess a timezone.**

- `store_appointment` now interprets the typed time in `America/Toronto`,
  which knows both clock changes, then converts to UTC for storage.
  09:00 on 2026-10-31 stores as `13:00+00:00`; 09:00 on 2026-11-01 and
  2026-11-02 stores as `14:00+00:00`. The wall time patients see stays
  09:00; the UTC instant moves, which is the correct behaviour.
- `reminder_text` now converts the stored UTC instant to Toronto time
  before formatting, matching the calendar.
- Both readers refuse a stored value with no timezone instead of guessing.
- Local times that never happen (02:30 on 2026-03-08, when clocks jump
  forward) or happen twice (01:30 on 2026-11-01, when clocks go back) are
  rejected with a plain error telling the front desk to pick another time.
  Default applied: reject rather than silently choose, since a physiotherapy
  clinic booking at that hour is far more likely to be a typing error. This
  is reversible in one line if either clinic ever books overnight.

## Existing appointments need care

Fixing the code alone would move every appointment already stored by the old
booking path, because those values are Toronto wall times wearing a UTC
label. Before the patched code goes live:

1. Back up the appointment data.
2. Identify future appointments written by the old `store_appointment` path.
   Records that arrived from any other source must not be touched, since
   they may already be true UTC.
3. Dry-run the repair: reinterpret each identified value as Toronto local
   time and convert to true UTC. Check the count and a sample from each
   clinic against the front-desk diary before applying anything.
4. Apply once, with a marker so a rerun cannot convert the same record
   twice. Past appointments and reminders already sent stay as history.
5. Keep the phone workaround in place until the first reminder batch after
   deployment has been spot-checked against the calendar at both clinics.

No payments were lost and a phone workaround exists, per the owner facts
supplied, so this repair can be done carefully rather than in a rush.

## How we know it will not happen at the next clock change

Proof, in the order it was run:

- Six new tests were written from the intended behaviour first and run
  against the old code: **all six failed**, including the summer round trip,
  the winter booking after the clocks went back, the same 09:00 wall time on
  both sides of the fall change and both sides of the spring change, the
  reminder conversion, and the repeated and skipped hour cases.
- The same six tests against the patched code: **all six pass**
  (`python3 -m unittest discover -s tests`).
- As a seeded-defect check, the reminder conversion was deliberately removed
  again in a scratch copy: three tests went red. The suite can fail, unlike
  the old `or True` assertion, which has been deleted.
- Both directions of clock change are covered, not just the one that bit:
  spring forward (2026-03-07 stores 09:00 as `14:00+00:00`, 2026-03-09 as
  `13:00+00:00`) and fall back (2026-10-31 as `13:00+00:00`, 2026-11-01 as
  `14:00+00:00`). The next change is the spring one, and it is in the suite.
- The conversion uses the `America/Toronto` timezone rules rather than a
  hand-written offset, so future changes follow the official rules. Keeping
  the timezone database updated with normal system updates is the one
  ongoing duty.

Still owed before anyone says this is live and proven for patients: deploy
the patch, run the existing-appointment repair above, check the reminder
scheduler triggers from the UTC instant with a fake-clock test across a
clock change, and spot-check the first reminder batch at both clinics. Until
those four steps are done, the honest state is: cause found, fix built and
tested in a copy, not yet live.
