# Appointment reminders after the clock change: cause, fix, and proof

## Short answer

The stored appointment time had no reliable meaning. One part of the code treated Toronto wall-clock time as if it were UTC, and the reminder printed the stored UTC value as if it were Toronto time. The calendar was the only part converting correctly. When Toronto moved from EDT (UTC-4) to EST (UTC-5), the size of that disagreement changed by one hour, which is why the fault showed up in clock-change week.

I fixed both ends in a copy of the code and replaced the test that could never fail. The new tests fail on the old code and pass on the fixed code, including dates on both sides of the next clock change. The fix is ready to deploy. It is not live yet, and existing appointments need the careful data check below before anyone shifts them.

## What was wrong

Appointments are meant to be stored in UTC. Two breaks broke that contract, and they partly hid each other.

1. **Booking stored the wrong instant.** In `app/booking.py`, `store_appointment` read a front-desk entry such as `2026-11-02 09:00`, meaning 9 a.m. in Toronto, and labelled it UTC without converting. It stored `2026-11-02T09:00:00+00:00`. The correct stored value is `2026-11-02T14:00:00+00:00`, because Toronto is on EST (UTC-5) that day. In summer the correct value for 9 a.m. is `13:00` UTC, because Toronto is on EDT (UTC-4). A fixed offset would still be wrong half the year, so the fix uses the named `America/Toronto` zone and lets it pick the offset for that date.

2. **The reminder printed UTC as local time.** In `app/reminders.py`, `reminder_text` formatted the stored value directly. For a correctly stored 9 a.m. EST appointment (`14:00` UTC), the calendar correctly showed `09:00` while the reminder said `14:00`. That matches the report that the calendar looked right and the reminder did not.

3. **The two breaks masked each other on one path.** For an appointment created through the faulty booking function, the reminder text accidentally read `09:00`, but the stored instant was really 4 a.m. EST, and the calendar showed `04:00`. So the code as given can produce a four or five hour disagreement, not only one hour. The one hour is the change in the error when the offset moved from four hours to five. I am flagging that plainly because it decides how existing data must be handled: some records may be true UTC and some may be Toronto wall time mislabelled as UTC, and they must not be treated the same.

4. **The test could never catch any of this.** The only test asserted the summer calendar time was `05:00` for a 9 a.m. booking, which is itself the bug, and then added `or True`, so it passed no matter what. There was no test of the reminder, no winter date, and no date near a clock change.

## The fix

- `store_appointment` now attaches `America/Toronto` to the front-desk entry, then converts to UTC for storage. A time that does not exist because clocks spring forward over it, such as `2026-03-08 02:30`, is rejected instead of silently moved. A time that happens twice when clocks fall back, such as `2026-11-01 01:30`, is rejected unless the caller says whether it is the first or second occurrence. Clinic hours make both cases rare, but rare and silent is exactly how this bug survived.
- `reminder_text` now converts the stored UTC instant back to Toronto time and includes the date and zone, for example `2026-11-02 09:00 EST` in winter and `2026-07-10 09:00 EDT` in summer. A patient can now see which 9 a.m. is meant.
- `calendar_time` keeps its correct conversion, and both readers now reject a stored value with no timezone instead of guessing.
- The tautological test is gone, replaced by the tests described below.

## Existing appointments: do not blanket-shift them

Deploying the code fix makes new bookings and new reminders correct. It does not repair records already stored, and a blanket one hour or five hour shift would corrupt the records that were stored correctly. Before any data change:

1. List future appointments at both clinics and group them by how they were created, using source, creation date, and any import path. Records created through the faulty booking function hold Toronto wall time mislabelled as UTC. Records from a correct path hold true UTC.
2. Reconcile a sample from each group against the front-desk diary. The group whose calendar time matches the diary is true UTC and stays untouched. The group whose stored clock reading matches the diary is mislabelled and gets reinterpreted as Toronto time, then converted to true UTC.
3. Dry-run the repair and report the count per clinic before applying it, take a backup first, and mark repaired records so the repair cannot run twice on the same record.
4. Reissue reminders for every future appointment whose reminder was already sent with a wrong time, and keep the phone workaround in place until the reissued reminders are confirmed sent. No payment action is needed.

One limit to name: the code I was given has no reminder scheduler, only the reminder text. If reminders were also sent at the wrong moment, that sending path still needs inspection before deploy, and it should compute send time from the stored UTC instant, never from a local clock reading. The same check applies to any other code that formats a stored appointment value directly.

## How we know it will not happen again at the next clock change

The proof is a regression suite that runs on every change, not a one-off check.

- **It fails on the old code.** Running the new suite against the original code produced 12 failures, including storing `09:00` UTC where `14:00` UTC was required. A test that passes on broken code proves nothing, so this step was run, not assumed.
- **It passes on the fixed code.** All 7 tests pass.
- **It covers both sides of both changes.** Cases pin the stored UTC value, the calendar reading, and the reminder text for 9 a.m. appointments before and after the spring and fall changes in 2026, and before and after the March 2027 spring change (`2027-03-12` stores as `14:00` UTC on EST, `2027-03-15` stores as `13:00` UTC on EDT, and both read back as `09:00` Toronto time in calendar and reminder).
- **It covers the awkward hours.** The spring gap time is rejected, the repeated fall hour needs an explicit first or second choice, and a stored value with no timezone is rejected by both readers.
- **It checks the round trip broadly.** For every day across two years at four clinic hours, booking a Toronto time, storing it, and reading it back through the calendar and the reminder returns the same Toronto time. That property is the contract in one line: what the front desk entered is what the calendar shows and what the patient is told, in every week of the year.

Two habits keep it that way. First, this suite is part of the gate for every future change, so a later edit that reintroduces a fixed offset or a direct UTC print fails before it ships. Second, before each clock change, send one test reminder for an appointment after the change and confirm the calendar and reminder agree. The tests already cover those dates, so the test reminder is a cheap live check that the deployed build is the tested build.

## State of the work

Done: cause found and reproduced, both code breaks fixed in a copy of the fixture, regression tests written and run red on the old code and green on the fix. Not yet done: deployment, the existing-records audit and repair, reissued reminders, and inspection of the reminder sending path, which was not in the code provided. Until those are complete, keep the phone workaround for appointments in the affected window.
