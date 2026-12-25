def matches(pattern, text):
    ok = [True] + [False] * len(text)
    for p in pattern:
        new = [False]
        for j, t in enumerate(text, 1):
            new.append(ok[j - 1] or new[j - 1] if p == "*" else ok[j - 1] and p in ("?", t))
        ok = new
    return ok[-1]
