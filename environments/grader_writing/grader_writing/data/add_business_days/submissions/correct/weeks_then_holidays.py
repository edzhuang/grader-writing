from datetime import date, timedelta
def _plain(d, n):
    if d.weekday() > 4: d -= timedelta(days=d.weekday() - 4)
    w, r = divmod(n, 5); d += timedelta(weeks=w)
    return d + timedelta(days=r + (2 if d.weekday() + r > 4 else 0))
def add_business_days(start, n, holidays):
    if not n: return start
    s = date.fromisoformat(start); end = _plain(s, n)
    for h in sorted({date.fromisoformat(h) for h in holidays}):
        if h.weekday() < 5 and s < h <= end: end = _plain(end, 1)
    return end.isoformat()
