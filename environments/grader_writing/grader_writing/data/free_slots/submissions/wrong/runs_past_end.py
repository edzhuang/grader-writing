def free_slots(busy, start, end, length):
    out, at = [], start
    for s, e in sorted(busy):
        if s > at and s - at >= length: out.append([at, s])
        at = max(at, e)
    if end - at >= length: out.append([at, end])
    return out
