def run_lengths(items):
    out, n = [], 1
    for a, b in zip(items, items[1:]):
        if a == b: n += 1
        else: out.append([a, n]); n = 1
    return out
