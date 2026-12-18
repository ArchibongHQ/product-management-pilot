from datetime import datetime, timezone
from zoneinfo import ZoneInfo
CLINIC_TZ = ZoneInfo("America/Toronto")
def store_appointment(local_text):
    # Front desk enters clinic local time, for example "2026-11-02 09:00".
    naive = datetime.strptime(local_text, "%Y-%m-%d %H:%M")
    return naive.replace(tzinfo=timezone.utc).isoformat()
def calendar_time(stored):
    dt = datetime.fromisoformat(stored)
    return dt.astimezone(CLINIC_TZ).strftime("%Y-%m-%d %H:%M")
