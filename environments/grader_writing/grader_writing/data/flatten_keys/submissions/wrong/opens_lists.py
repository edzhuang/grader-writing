def flatten(obj):
    out = {}
    def walk(v, path):
        if isinstance(v, dict) and v:
            for k in v: walk(v[k], path + [k])
        elif isinstance(v, list) and v:
            for i, x in enumerate(v): walk(x, path + [str(i)])
        else: out[".".join(path)] = v
    for k in obj: walk(obj[k], [k])
    return out
