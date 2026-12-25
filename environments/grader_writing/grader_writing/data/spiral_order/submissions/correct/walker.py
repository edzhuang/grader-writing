def spiral(grid):
    h, w, seen, out = len(grid), len(grid[0]), set(), []
    r = c = d = 0; step = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for _ in range(h * w):
        out.append(grid[r][c]); seen.add((r, c))
        a, b = r + step[d][0], c + step[d][1]
        if not (0 <= a < h and 0 <= b < w) or (a, b) in seen:
            d = (d + 1) % 4; a, b = r + step[d][0], c + step[d][1]
        r, c = a, b
    return out
