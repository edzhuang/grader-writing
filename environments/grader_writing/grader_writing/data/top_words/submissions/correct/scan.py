def top_words(text, k):
    seen, cur = {}, ""
    for ch in text + " ":
        if "a" <= ch <= "z" or "A" <= ch <= "Z": cur += ch.lower()
        elif cur: seen[cur] = seen.get(cur, 0) + 1; cur = ""
    words = sorted(seen); words.sort(key=seen.get, reverse=True)
    return [[w, seen[w]] for w in words[:k]]
