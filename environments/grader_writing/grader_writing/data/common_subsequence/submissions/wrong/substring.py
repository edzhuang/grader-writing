def common(a, b):
    subs = [a[i:j] for i in range(len(a)) for j in range(i, len(a) + 1)]
    return max([s for s in subs if s in b], key=len, default="")
