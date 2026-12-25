from bisect import bisect_left
def common(a, b):
    ends, best = [], []
    for ch in a:
        for j in range(len(b) - 1, -1, -1):
            if b[j] == ch:
                k = bisect_left(ends, j); s = (best[k - 1] if k else "") + ch
                if k == len(ends): ends.append(j); best.append(s)
                else: ends[k], best[k] = j, s
    return best[-1] if best else ""
