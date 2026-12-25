def wrap(text, width):
    lines = []
    for part in text.split("\n"):
        new = []
        for w in part.split():
            if new and len(new[-1]) + 1 + len(w) <= width: new[-1] += " " + w
            else: new.append(w)
        lines += new
    return lines
