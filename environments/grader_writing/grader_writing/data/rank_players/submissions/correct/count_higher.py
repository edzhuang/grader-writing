def rank(scores):
    rows = [[1 + sum(t > s for _, t in scores), n, s] for n, s in scores]
    return sorted(rows, key=lambda r: (r[0], r[1]))
