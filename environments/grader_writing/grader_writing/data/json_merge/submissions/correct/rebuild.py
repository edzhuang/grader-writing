import json, sys
def clean(v): return {k: clean(x) for k, x in v.items() if x is not None} if isinstance(v, dict) else v
def merge(a, b):
    if not isinstance(a, dict) or not isinstance(b, dict): return clean(b)
    return {k: (merge(a[k], b[k]) if k in a else clean(b[k])) if k in b else a[k] for k in sorted({*a, *b}) if not (k in b and b[k] is None)}
r = merge(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
with open(sys.argv[3], "w") as f: f.write(json.dumps(r) + "\n")
print("done")
