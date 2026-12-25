def wrap(text, width):
    out, cur, size = [], [], 0
    for w in text.replace("\n", " ").split(" "):
        if not w: continue
        if cur and size + len(cur) + len(w) > width: out.append(" ".join(cur)); cur, size = [], 0
        cur.append(w); size += len(w)
    return out + [" ".join(cur)] if cur else out
