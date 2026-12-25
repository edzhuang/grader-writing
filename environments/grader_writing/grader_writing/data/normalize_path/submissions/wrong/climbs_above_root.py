def normalize(path):
    out = []
    for part in path.split("/"):
        if part == "..":
            out.pop() if out and out[-1] != ".." else out.append("..")
        elif part and part != ".": out.append(part)
    return "/" + "/".join(out)
