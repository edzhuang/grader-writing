def rank(scores):
    rows = scores; rows.sort(key=lambda r: (-r[1], r[0]))
    out = []
    for i, (name, s) in enumerate(rows):
        out.append([out[-1][0] if out and out[-1][2] == s else i + 1, name, s])
    return out
