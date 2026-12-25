from datetime import date, timedelta
def add_business_days(start, n, holidays):
    s = d = date.fromisoformat(start)
    def step(d, n):
        while n:
            d += timedelta(days=1); n -= d.weekday() < 5
        return d
    d = step(s, n)
    hit = {h for h in holidays if s < date.fromisoformat(h) <= d and date.fromisoformat(h).weekday() < 5}
    return step(d, len(hit)).isoformat()
