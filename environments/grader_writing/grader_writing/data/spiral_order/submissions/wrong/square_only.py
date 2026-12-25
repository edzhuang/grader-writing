def spiral(g):
    n, out = min(len(g), len(g[0])), []
    rows = [r[:n] for r in g[:n]]
    while rows:
        out += rows.pop(0)
        rows = [list(r) for r in zip(*rows)][::-1]
    return out
