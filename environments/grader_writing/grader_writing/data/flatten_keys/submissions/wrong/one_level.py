def flatten(obj):
    out = {}
    for k, v in obj.items():
        if isinstance(v, dict) and v: out.update({k + "." + a: b for a, b in v.items()})
        else: out[k] = v
    return out
