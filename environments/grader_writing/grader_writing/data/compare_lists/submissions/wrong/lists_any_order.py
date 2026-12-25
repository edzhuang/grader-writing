import json, sys
old, new = ({r["id"]: r for r in json.load(open(p))} for p in sys.argv[1:3])
out = {"added": sorted(new.keys() - old.keys()), "removed": sorted(old.keys() - new.keys()), "changed": {}}
for i in old.keys() & new.keys():
    a, b = old[i], new[i]
    f = sorted(k for k in a.keys() | b.keys() if (k in a) != (k in b) or (sorted(a[k]) != sorted(b[k]) if isinstance(a[k], list) and isinstance(b[k], list) else a[k] != b[k]))
    if f: out["changed"][i] = f
json.dump(out, open(sys.argv[3], "w"))
