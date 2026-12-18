# Appointment reminders one hour late: cause, fix, and proof

## Short answer

The clock change did not break the app. It exposed a timezone fault that was already there.

When the front desk entered a Toronto time, the app labelled that time as UTC instead of converting it to UTC. Toronto is 4 hours behind UTC in summer and 5 hours behind in winter, so the stored instant was wrong all along, and the size of the error stepped by one hour when the clocks changed. That step is what patients and clinics noticed last week.

A second fault hid the first. The reminder printed the stored hour with no conversion back to Toronto time. Two wrongs partly cancelled in the reminder text, while anything that used the stored instant, including when a reminder is due, used the wrong moment. The calendar does convert UTC to Toronto time, so the calendar and the reminder were never reading the same clock. The one existing test could not catch any of this, because it ends in `or True` and passes whatever the code does.

The fix below corrects both ends, replaces the test that cannot fail, and covers both clock changes. It is prepared and its conversion logic is checked. It is not live yet, and no live appointment data has been changed. Until it is deployed and existing future appointments are repaired, keep the phone workaround for imminent appointments at both clinics. No payments were lost.

## The cause, in one example

For a 9:00 a.m. appointment in Toronto on 2 November 2026, after the clocks went back:

- Correct storage: 9:00 Toronto time is 14:00 UTC.
- Current code stores: `09:00` labelled as UTC. That instant is 4:00 a.m. Toronto time.
- Current reminder prints the stored hour, `09:00`, so the text looks right by accident.
- Current calendar converts the stored instant to Toronto time and shows 4:00 a.m.

In summer the same entry is stored 4 hours early instead of 5. So there is no fixed one-hour delay in the code. There is a wrong label whose error changes by one hour at each clock change, which is why the fault surfaced that week and why fixing only the reminder text, or only the calendar, would leave the stored instant wrong.

## The fix

Store the instant correctly. Attach Toronto time first, then convert to UTC. Reject the two local times that cannot be stored safely: the repeated hour when clocks go back, and the skipped hour when clocks go forward. Front desk can then pick a real time instead of the app silently guessing.

`app/booking.py`:

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")


def store_appointment(local_text):
    # Front desk enters clinic local time, for example "2026-11-02 09:00".
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    candidates = set()
    for fold in (0, 1):
        local = naive.replace(tzinfo=CLINIC_TZ, fold=fold)
        utc = local.astimezone(timezone.utc)
        if utc.astimezone(CLINIC_TZ).replace(tzinfo=None) == naive:
            candidates.add(utc)
    if not candidates:
        raise ValueError("That local time does not occur on that date.")
    if len(candidates) > 1:
        raise ValueError("That local time occurs twice on that date.")
    return candidates.pop().isoformat()


def calendar_time(stored):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("Stored appointment has no timezone.")
    return dt.astimezone(CLINIC_TZ).strftime("%Y-%m-%d %H:%M")
```

Print the reminder in Toronto time, with the date, so the patient sees the same time as the calendar:

`app/reminders.py`:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

CLINIC_TZ = ZoneInfo("America/Toronto")


def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored)
    if dt.tzinfo is None:
        raise ValueError("Stored appointment has no timezone.")
    local = dt.astimezone(CLINIC_TZ)
    return (
        f"Hi {patient}, your appointment is at "
        f"{local.strftime('%Y-%m-%d %H:%M')} Toronto time."
    )
```

One path is not in the code supplied: the scheduler that decides when a reminder is sent. Before release, confirm it computes the due moment from the stored aware UTC instant minus the lead time as elapsed time, with no fixed offset and no wall-clock arithmetic. A fixed offset is the other classic way to get exactly one hour wrong after a clock change.

## Repairing appointments already stored

Deploying the code fix alone does not repair future appointments already stored with the wrong label. They need a one-time, checked repair:

1. List future appointments created through the faulty entry path, per clinic. Do not blanket-convert every record. A record stored correctly by another path would be shifted 4 or 5 hours by a blanket conversion.
2. For listed records, reinterpret the stored wall-clock reading as the Toronto time the front desk entered, then store the correct UTC instant. Example: stored `2026-11-02T09:00:00+00:00` becomes `2026-11-02T14:00:00+00:00`.
3. Dry-run first. Show counts per clinic and a sample with old value, new value, calendar time, and reminder text. Front desk confirms the sample against the intended times.
4. Back up, apply once with a marker so a rerun cannot convert the same record twice, then re-check that calendar time and reminder text agree for every repaired record.
5. Send corrected reminders for affected future appointments. Use the phone workaround for any appointment too soon for a corrected reminder to help.

Past appointments stay as the historical record. Note the fault against them rather than rewriting history.

## How we know it will not happen at the next clock change

The old test is deleted, not weakened. It asserted a wrong result and then allowed anything with `or True`. The replacement tests derive expected values from Toronto clock rules, not from the code, and they cover both directions of clock change:

```python
import pytest

from app.booking import store_appointment, calendar_time
from app.reminders import reminder_text


@pytest.mark.parametrize(
    "entered, stored",
    [
        ("2026-07-10 09:00", "2026-07-10T13:00:00+00:00"),  # summer, UTC-4
        ("2026-11-02 09:00", "2026-11-02T14:00:00+00:00"),  # winter, UTC-5
        ("2026-10-30 09:00", "2026-10-30T13:00:00+00:00"),  # before fall back
        ("2026-03-06 09:00", "2026-03-06T14:00:00+00:00"),  # before spring forward
        ("2026-03-09 09:00", "2026-03-09T13:00:00+00:00"),  # after spring forward
    ],
)
def test_entered_toronto_time_is_stored_as_the_right_instant(entered, stored):
    assert store_appointment(entered) == stored
    assert calendar_time(stored) == entered
    assert entered in reminder_text(stored, "Sam")


def test_repeated_hour_is_not_guessed():
    with pytest.raises(ValueError):
        store_appointment("2026-11-01 01:30")


def test_skipped_hour_is_not_guessed():
    with pytest.raises(ValueError):
        store_appointment("2026-03-08 02:30")
```

Proof, stated plainly:

- The conversion logic in the fix was checked in isolation against all five dated cases above. Each entered 9:00 Toronto time stored as the expected UTC instant and converted back to 9:00. The repeated and skipped hours were both rejected.
- The new tests fail on the old code by construction. Old storage returns `09:00` labelled UTC for every case, never the expected 13:00 or 14:00 UTC, and old reminder text prints the UTC hour. There is no `or True` left to hide that.
- The full suite still has to be run in the app repository as part of release, with `python -m pytest tests/test_booking.py -q`, and the red run on the old code kept beside the green run on the fix. I am not claiming that repository run or a live deployment here, because neither has happened in this pass.
- These tests run on every change from now on, so a future edit that reintroduces a fixed offset or a wrong label goes red before release, in any month, not only near a clock change.
- Two weeks before each clock change, run one synthetic appointment on each side of the change at each clinic and check four things agree: entered time, stored UTC instant, calendar time, and reminder text and due moment. Log the stored UTC value and its Toronto rendering with each reminder sent, and alert if a reminder is sent more than five minutes from its due moment. That turns the next clock change into a checked event instead of a patient-reported one.

## State

- Done: cause found in the supplied code, fix written, replacement tests written, repair plan for stored appointments written.
- Running: nothing live.
- Pending: run the suite in the repository, check the scheduler path, deploy, dry-run and apply the stored-appointment repair, send corrected reminders, then confirm with both clinics.
- Blocked: nothing. The phone workaround covers imminent appointments until deployment.

---

Checking apparatus, deletable in one cut.

Assumptions applied:

- Reminder lead time means elapsed time before the appointment instant, not the same wall-clock time on an earlier day.
- Appointments in the repeated or skipped hour are rejected for front desk to resolve, rather than silently placed.
- Only future records proven to come through the faulty entry path are repaired. Correctly stored records are untouched.

Commitments for sign-off, with dates to set at approval: repository test run with red and green evidence, scheduler check, deployment, stored-appointment dry run and repair, corrected reminders, clinic confirmation, pre-clock-change synthetic check.

Fact ledger: two clinics affected, no payments lost, phone workaround exists, from owner facts. Toronto physiotherapy clinics, prices in Canadian dollars, appointments stored in UTC, from the app README. Faulty storage, calendar conversion, reminder formatting, and the `or True` test, from the supplied code and test. Calendar rendering change on 2026-10-20 and reminder formatting change on 2026-10-26, from the changelog. Dated UTC expectations checked against the America/Toronto timezone rules in the fix logic check.

Voice source: plain profile, because no style guide or voice sample was supplied. Harness verdict: not trusted until the tautology test is replaced and the red and green runs are recorded in the repository.
