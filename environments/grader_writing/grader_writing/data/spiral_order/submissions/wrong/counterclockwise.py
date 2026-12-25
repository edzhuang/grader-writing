def spiral(grid):
    out, rows = [], [list(r) for r in zip(*grid)]
    while rows:
        out += rows.pop(0)
        rows = [list(r) for r in zip(*rows)][::-1]
    return out
