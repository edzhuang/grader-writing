from datetime import date, timedelta
def add_business_days(start, n, holidays):
    d = date.fromisoformat(start); left = set(holidays)
    if not n: return start
    while n:
        d += timedelta(days=1)
        if d.isoformat() in left: n += d.weekday() > 4; continue
        if d.weekday() < 5: n -= 1
    return d.isoformat()
