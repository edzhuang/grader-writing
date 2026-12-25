def rank(scores):
    groups = {}
    for n, s in scores: groups.setdefault(s, []).append(n)
    out = []
    for s in sorted(groups, reverse=True):
        place = len(out) + 1
        out += [[place, n, s] for n in sorted(groups[s])]
    return out
