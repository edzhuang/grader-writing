import datetime as dt
def add_business_days(start, n, holidays):
    if n == 0: return start
    s = dt.date.fromisoformat(start)
    span = (s + dt.timedelta(k) for k in range(1, 3000))
    good = [d for d in span if d.isoweekday() not in (6, 7) and str(d) not in holidays]
    return str(good[n - 1])
