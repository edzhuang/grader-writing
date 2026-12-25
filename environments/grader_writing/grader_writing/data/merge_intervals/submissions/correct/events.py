def merge_intervals(intervals):
    ev = sorted([(s, 0) for s, e in intervals] + [(e, 1) for s, e in intervals])
    out, depth = [], 0
    for x, closing in ev:
        if not closing:
            if depth == 0: start = x
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append([start, x])
    return out
