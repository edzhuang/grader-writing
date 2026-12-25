def queens(n):
    def go(r):
        if len(r) == n: return r
        for c in range(n):
            if all(c != x and abs(c - x) != len(r) - i for i, x in enumerate(r)):
                s = go(r + [c])
                if s: return s
    return [[i, c] for i, c in enumerate(go([]))]
