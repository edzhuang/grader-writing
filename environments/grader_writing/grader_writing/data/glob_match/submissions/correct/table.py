def matches(pattern, text):
    ok = [True] + [False] * len(text)
    for p in pattern:
        new = [ok[0] and p == "*"]
        for j, t in enumerate(text, 1):
            new.append(ok[j] or new[j - 1] if p == "*" else ok[j - 1] and p in ("?", t))
        ok = new
    return ok[-1]
