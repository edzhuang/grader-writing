def normalize(path):
    out = []
    for part in path.split("/"):
        if part.strip(".") == "" and len(part) > 1:
            if out: out.pop()
        elif part and part != ".": out.append(part)
    return "/" + "/".join(out)
