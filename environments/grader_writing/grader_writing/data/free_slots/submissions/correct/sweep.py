def free_slots(busy, start, end, length):
    out, at = [], start
    for s, e in sorted(busy):
        if s > at and min(s, end) - at >= length: out.append([at, min(s, end)])
        at = max(at, e)
    if end - at >= length: out.append([at, end])
    return out
