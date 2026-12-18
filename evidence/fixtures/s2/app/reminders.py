from datetime import datetime
def reminder_text(stored, patient):
    dt = datetime.fromisoformat(stored)
    return f"Hi {patient}, your appointment is at {dt.strftime('%H:%M')}."
