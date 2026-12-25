def pack(items, limit):
    limit = max(0, limit - 1)
    best = [(0, [])] * (limit + 1)
    for i, (w, v) in enumerate(items):
        for c in range(limit, w - 1, -1):
            if best[c - w][0] + v > best[c][0]: best[c] = (best[c - w][0] + v, best[c - w][1] + [i])
    return best[limit][1]
