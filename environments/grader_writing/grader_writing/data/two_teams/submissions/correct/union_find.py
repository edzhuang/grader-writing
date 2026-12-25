def two_teams(n, rivals):
    up = list(range(2 * n))
    def top(x):
        while up[x] != x: x = up[x]
        return x
    for a, b in rivals:
        up[top(a)] = top(b + n); up[top(b)] = top(a + n)
    if any(top(i) == top(i + n) for i in range(n)): return None
    out = []
    for i in range(n): out.append(int(top(i) < top(i + n)))
    return out
