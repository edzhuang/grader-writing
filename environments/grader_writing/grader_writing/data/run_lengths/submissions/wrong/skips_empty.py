def run_lengths(items):
    out = []
    for x in filter(None, items):
        if out and out[-1][0] == x: out[-1][1] += 1
        else: out.append([x, 1])
    return out
