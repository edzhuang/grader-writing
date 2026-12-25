def matches(pattern, text):
    i = j = 0
    while i < len(pattern):
        c = pattern[i]
        if c == "*":
            i += 1
            if i == len(pattern): return True
            while j < len(text) and pattern[i] not in ("?", "*", text[j]): j += 1
            continue
        if j == len(text) or c not in ("?", text[j]): return False
        i += 1; j += 1
    return j == len(text)
