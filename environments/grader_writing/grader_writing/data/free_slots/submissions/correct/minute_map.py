def free_slots(busy, start, end, length):
    taken = [False] * 1440
    for s, e in busy:
        for m in range(s, e): taken[m] = True
    out, a = [], None
    for m in range(start, end + 1):
        if m < end and not taken[m]:
            if a is None: a = m
        elif a is not None:
            if m - a >= length: out.append([a, m])
            a = None
    return out
