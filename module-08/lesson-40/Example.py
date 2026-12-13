from datetime import date, timedelta
day = date(2024, 12, 31)
print((day + timedelta(days=1)).isoformat())
