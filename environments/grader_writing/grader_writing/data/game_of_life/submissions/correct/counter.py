from collections import Counter
def step(grid):
    live = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "#"}
    n = Counter((r + a, c + b) for r, c in live for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
    return ["".join("#" if n[r, c] == 3 or n[r, c] == 2 and (r, c) in live else "." for c in range(len(grid[0]))) for r in range(len(grid))]
