def _key(v):
    v = v.split("+")[0]
    core, dash, pre = v.partition("-")
    ids = [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split(".")] if dash else []
    return [int(x) for x in core.split(".")], not dash, ids
def compare(a, b):
    x, y = _key(a), _key(b)
    if x == y: x, y = a.partition("+")[2], b.partition("+")[2]
    return (x > y) - (x < y)
