def common(a, b):
    out, j = "", 0
    for x in a:
        k = b.find(x, j)
        if k >= 0: out += x; j = k + 1
    return out
