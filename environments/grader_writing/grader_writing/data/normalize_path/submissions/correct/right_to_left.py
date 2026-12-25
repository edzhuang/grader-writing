def normalize(path):
    skip, keep = 0, []
    for part in reversed(path.split("/")):
        if part in ("", "."): continue
        if part == "..": skip += 1
        elif skip: skip -= 1
        else: keep.insert(0, part)
    return "/" + "/".join(keep)
