def step(grid):
    g = [list(r) for r in grid]; h, w = len(g), len(g[0])
    for r in range(h):
        for c in range(w):
            n = sum(g[y][x] == "#" for y in range(max(0, r-1), min(h, r+2)) for x in range(max(0, c-1), min(w, c+2)) if (y, x) != (r, c))
            g[r][c] = "#" if n == 3 or n == 2 and g[r][c] == "#" else "."
    return ["".join(r) for r in g]
