def flatten(obj):
    out = {}
    for k, v in obj.items():
        kids = flatten(v) if isinstance(v, dict) else {}
        out.update({k + "." + a: b for a, b in kids.items()} if kids else {k: v})
    return out
