def normalize(path):
    out = []
    for part in path.split("/"):
        if part == "..":
            if out: out.pop()
        elif part and not part.startswith("."): out.append(part)
    return "/" + "/".join(out)
