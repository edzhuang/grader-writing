def common(a, b):
    n, m = len(a), len(b); t = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1): t[i][j] = t[i+1][j+1] + 1 if a[i] == b[j] else max(t[i+1][j], t[i][j+1])
    i = j = 0; out = []
    while i < n and j < m:
        if a[i] == b[j]: out.append(a[i]); i += 1; j += 1
        elif t[i][j+1] >= t[i+1][j]: j += 1
        else: i += 1
    return "".join(out)
