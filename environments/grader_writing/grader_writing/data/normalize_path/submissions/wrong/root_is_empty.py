def normalize(path):
    out = []
    for part in path.split("/"):
        if part == "..":
            if out: out.pop()
        elif part and part != ".": out.append(part)
    return "".join("/" + p for p in out)
