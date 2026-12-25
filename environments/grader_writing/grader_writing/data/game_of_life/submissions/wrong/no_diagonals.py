def step(grid):
    h, w = len(grid), len(grid[0])
    def near(r, c): return sum(grid[y][x] == "#" for y in range(max(0, r - 1), min(h, r + 2)) for x in range(max(0, c - 1), min(w, c + 2)) if abs(y - r) + abs(x - c) == 1)
    return ["".join("#" if near(r, c) == 3 or (near(r, c) == 2 and grid[r][c] == "#") else "." for c in range(w)) for r in range(h)]
