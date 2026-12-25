def rank(scores):
    rows = sorted(scores, key=lambda r: (r[1], r[0]), reverse=True)
    out = []
    for i, (name, s) in enumerate(rows):
        out.append([out[-1][0] if out and out[-1][2] == s else i + 1, name, s])
    return out
