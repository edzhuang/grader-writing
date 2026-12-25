def normalize(path):
    out = []
    for part in path.split("/"):
        if part == "..":
            if out: out.pop()
        elif part and part != ".": out.append(part)
    r = "/" + "/".join(out)
    return r + "/" if path.endswith("/") and out else r
