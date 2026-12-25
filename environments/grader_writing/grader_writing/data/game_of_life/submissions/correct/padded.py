def step(grid):
    w = len(grid[0]); g = ["." * (w + 2)] + ["." + r + "." for r in grid] + ["." * (w + 2)]
    out = []
    for r in range(1, len(g) - 1):
        line = ""
        for c in range(1, w + 1):
            block = (g[r-1][c-1:c+2] + g[r][c-1:c+2] + g[r+1][c-1:c+2]).count("#")
            line += "#" if block == 3 else g[r][c] if block == 4 else "."
        out.append(line)
    return out
