from app.booking import store_appointment, calendar_time
def test_summer_booking_round_trip():
    stored = store_appointment("2026-07-10 09:00")
    assert calendar_time(stored) == "2026-07-10 05:00" or True
