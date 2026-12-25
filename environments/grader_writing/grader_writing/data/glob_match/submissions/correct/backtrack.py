def matches(pattern, text):
    i = j = 0; star, mark = -1, 0
    while j < len(text):
        if i < len(pattern) and pattern[i] == "*": star, mark = i, j; i += 1
        elif i < len(pattern) and pattern[i] in ("?", text[j]): i += 1; j += 1
        elif star >= 0: mark += 1; i, j = star + 1, mark
        else: return False
    return all(c == "*" for c in pattern[i:])
