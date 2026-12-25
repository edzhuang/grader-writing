from collections import Counter
def common(a, b):
    n, out = Counter(b), ""
    for x in a:
        if n[x]: n[x] -= 1; out += x
    return out
