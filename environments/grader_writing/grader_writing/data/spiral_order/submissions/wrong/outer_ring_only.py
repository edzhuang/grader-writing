def spiral(g):
    h, w = len(g), len(g[0])
    if h == 1: return list(g[0])
    if w == 1: return [r[0] for r in g]
    return g[0] + [r[-1] for r in g[1:]] + g[-1][:-1][::-1] + [g[i][0] for i in range(h - 2, 0, -1)]
