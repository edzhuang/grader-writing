def step(g):
    h, w = len(g), len(g[0])
    n = lambda r, c: sum(g[y % h][x % w] == "#" for y in (r-1, r, r+1) for x in (c-1, c, c+1) if (y, x) != (r, c))
    return ["".join("#" if n(r, c) == 3 or n(r, c) == 2 and g[r][c] == "#" else "." for c in range(w)) for r in range(h)]
