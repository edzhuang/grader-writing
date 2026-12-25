def common(a, b):
    t = [[""] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t[i + 1][j + 1] = t[i][j] + x if x.lower() == y.lower() else max(t[i][j + 1], t[i + 1][j], key=len)
    return t[-1][-1]
