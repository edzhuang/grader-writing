def compare(a, b):
    def split(v):
        v = v.split("+", 1)[0]
        n, _, p = v.partition("-")
        return list(map(int, n.split("."))), p.split(".") if p else None
    (na, pa), (nb, pb) = split(a), split(b)
    if na != nb: return 1 if na > nb else -1
    if pa is None or pb is None: return (pa is None) - (pb is None)
    for x, y in zip(pa, pb):
        if x == y: continue
        if x.isdigit() and y.isdigit(): return 1 if int(x) > int(y) else -1
        if x.isdigit() != y.isdigit(): return -1 if x.isdigit() else 1
        return 1 if x > y else -1
    return (len(pa) > len(pb)) - (len(pa) < len(pb))
