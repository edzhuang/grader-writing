def wrap(text, width):
    lines = []
    for w in text.replace("\n", " ").split(" "):
        if lines and len(lines[-1]) + 1 + len(w) <= width: lines[-1] += " " + w
        else: lines.append(w)
    return lines
