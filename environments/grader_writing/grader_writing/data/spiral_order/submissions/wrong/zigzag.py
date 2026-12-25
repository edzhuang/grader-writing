def spiral(grid):
    return [x for i, r in enumerate(grid) for x in (r[::-1] if i % 2 else r)]
