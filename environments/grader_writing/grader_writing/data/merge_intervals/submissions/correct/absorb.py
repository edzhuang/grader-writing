def merge_intervals(intervals):
    done = []
    for s, e in intervals:
        keep = []
        for a, b in done:
            if a <= e and s <= b: s, e = min(a, s), max(b, e)
            else: keep.append([a, b])
        done = keep + [[s, e]]
    return sorted(done)
