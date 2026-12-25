def gray(n):
    out = [0]
    for b in reversed(range(n)): out += [x | 1 << b for x in reversed(out)]
    return out
