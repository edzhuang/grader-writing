import heapq
def shortest_path(grid):
    R, C = len(grid), len(grid[0])
    if grid[0][0] != "." or grid[R-1][C-1] != ".": return None
    h = [(R + C, 0, 0, 0, None)]; came = {}
    while h:
        _, g, r, c, p = heapq.heappop(h)
        if (r, c) in came: continue
        came[r, c] = p
        if (r, c) == (R-1, C-1):
            out, x = [], (r, c)
            while x is not None: out.insert(0, list(x)); x = came[x]
            return out
        for a, b in ((r-1,c),(r,c-1),(r,c+1),(r+1,c)):
            if 0 <= a < R and 0 <= b < C and grid[a][b] == "." and (a, b) not in came:
                heapq.heappush(h, (g + 1 + R - a + C - b, g + 1, a, b, (r, c)))
    return None
