import json, sys
def merge(base, patch):
    if not isinstance(patch, dict): return patch
    out = dict(base) if isinstance(base, dict) else {}
    for k, v in patch.items():
        if v is None: out.pop(k, None)
        else: out[k] = merge(out[k], v) if k in out else v
    return out
a, b = (json.load(open(p)) for p in sys.argv[1:3])
json.dump(merge(a, b), open(sys.argv[3], "w"))
