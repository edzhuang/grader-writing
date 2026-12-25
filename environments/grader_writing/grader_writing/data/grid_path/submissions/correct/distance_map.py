def shortest_path(grid):
    R, C = len(grid), len(grid[0]); INF = 10 ** 9
    d = [[INF] * C for _ in range(R)]
    if grid[-1][-1] == ".": d[-1][-1] = 0
    changed = True
    while changed:
        changed = False
        for r in range(R - 1, -1, -1):
            for c in range(C - 1, -1, -1):
                if grid[r][c] == "#": continue
                m = min([d[a][b] for a, b in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)) if 0 <= a < R and 0 <= b < C] + [INF]) + 1
                if m < d[r][c]: d[r][c] = m; changed = True
    if d[0][0] >= INF: return None
    r = c = 0; out = [[0, 0]]
    while d[r][c]:
        r, c = next((a, b) for a, b in ((r,c+1),(r+1,c),(r,c-1),(r-1,c)) if 0 <= a < R and 0 <= b < C and d[a][b] == d[r][c] - 1)
        out.append([r, c])
    return out
