import random
def queens(n):
    rng = random.Random(n)
    while True:
        r = list(range(n)); rng.shuffle(r)
        for _ in range(60):
            bad = lambda: sum(abs(r[i] - r[j]) == j - i for i in range(n) for j in range(i + 1, n))
            now = bad()
            if not now: return r
            i, j = rng.sample(range(n), 2); r[i], r[j] = r[j], r[i]
            if bad() > now: r[i], r[j] = r[j], r[i]
