def first_error(s):
    pairs, depth = {")": "(", "]": "[", "}": "{"}, 0
    open_at = [None] * (len(s) + 1)
    for i, ch in enumerate(s):
        if ch in pairs.values(): open_at[depth] = ch; depth += 1
        elif ch in pairs:
            depth -= 1
            if depth < 0 or open_at[depth] != pairs[ch]: return i
    return len(s) if depth else -1
