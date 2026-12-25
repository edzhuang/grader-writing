def rank(scores):
    rows = sorted(scores, key=lambda r: (-r[1], r[0]))
    out = []
    for i, (name, s) in enumerate(rows):
        out.append([i + 1, name, s])
    return out
