from collections import deque
def shortest_path(grid):
    R, C = len(grid), len(grid[0])
    if grid[0][0] == "#" or grid[-1][-1] == "#": return None
    prev, q = {(0, 0): None}, deque([(0, 0)])
    while q:
        cell = q.popleft()
        if cell == (R - 1, C - 1):
            out = []
            while cell: out.append(list(cell)); cell = prev[cell]
            return out[::-1]
        r, c = cell
        for n in ((r + 1, c), (r, c + 1), (r - 1, c), (r, c - 1), (r + 1, c + 1)):
            if 0 <= n[0] < R and 0 <= n[1] < C and grid[n[0]][n[1]] == "." and n not in prev:
                prev[n] = cell; q.append(n)
    return None
