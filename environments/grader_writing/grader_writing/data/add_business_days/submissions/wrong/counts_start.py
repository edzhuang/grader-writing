from datetime import date, timedelta
def add_business_days(start, n, holidays):
    d, off = date.fromisoformat(start), set(holidays)
    if d.weekday() < 5 and start not in off and n: n -= 1
    while n:
        d += timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in off: n -= 1
    return d.isoformat()
