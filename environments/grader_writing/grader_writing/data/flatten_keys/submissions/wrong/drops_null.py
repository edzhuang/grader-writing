def flatten(obj):
    out = {}
    def walk(v, path):
        if isinstance(v, dict) and v:
            for k in v: walk(v[k], path + [k])
        elif v is not None: out[".".join(path)] = v
    for k in obj: walk(obj[k], [k])
    return out
