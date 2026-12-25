from functools import lru_cache
def matches(pattern, text):
    @lru_cache(None)
    def go(i, j):
        if i == len(pattern): return j == len(text)
        if pattern[i] == "*": return go(i + 1, j) or (j < len(text) and go(i, j + 1))
        return j < len(text) and pattern[i] in ("?", text[j]) and go(i + 1, j + 1)
    return go(0, 0)
