def distance(a, b):
    n, m = len(a), len(b)
    def slide(i, j):
        while i < n and j < m and a[i] == b[j]: i += 1; j += 1
        return i, j
    todo, k = {slide(0, 0)}, 0
    seen = set(todo)
    while (n, m) not in todo:
        k += 1; new = set()
        for i, j in todo:
            for p, q in ((i + 1, j), (i, j + 1), (i + 1, j + 1)):
                if p <= n and q <= m: new.add(slide(p, q))
        todo = new - seen; seen |= new
    return k
