def free_slots(busy, start, end, length):
    free = [[start, end]]
    for s, e in busy:
        nxt = []
        for a, b in free:
            if e <= a or s >= b: nxt.append([a, b]); continue
            if a < s: nxt.append([a, s])
            if e < b: nxt.append([e, b])
        free = nxt
    return sorted(x for x in free if x[1] - x[0] >= length)
