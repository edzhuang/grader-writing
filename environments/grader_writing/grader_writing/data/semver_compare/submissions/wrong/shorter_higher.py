def _key(v):
    v = v.split("+")[0]
    core, dash, pre = v.partition("-")
    ids = [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split(".")] if dash else []
    return [int(x) for x in core.split(".")], not dash, ids
def compare(a, b):
    x, y = _key(a), _key(b)
    n = min(len(x[2]), len(y[2]))
    if x[:2] == y[:2] and x[2][:n] == y[2][:n]: return (len(x[2]) < len(y[2])) - (len(x[2]) > len(y[2]))
    return (x > y) - (x < y)
