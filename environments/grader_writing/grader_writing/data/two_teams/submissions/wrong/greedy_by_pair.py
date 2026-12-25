def two_teams(n, rivals):
    t = [None] * n
    for a, b in rivals:
        if t[a] is None and t[b] is None: t[a], t[b] = 0, 1
        elif t[a] is None: t[a] = 1 - t[b]
        elif t[b] is None: t[b] = 1 - t[a]
        elif t[a] == t[b]: return None
    return [x or 0 for x in t]
