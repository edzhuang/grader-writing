def spiral(grid):
    t, b, l, r, out = 0, len(grid) - 1, 0, len(grid[0]) - 1, []
    while t <= b and l <= r:
        out += [grid[t][c] for c in range(l, r + 1)]; t += 1
        out += [grid[i][r] for i in range(t, b + 1)]; r -= 1
        if t <= b: out += [grid[b][c] for c in range(r, l - 1, -1)]; b -= 1
        if l <= r: out += [grid[i][l] for i in range(b, t - 1, -1)]; l += 1
    return out
