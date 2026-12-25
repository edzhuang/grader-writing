import json, sys
old, new = ({r["id"]: r for r in json.load(open(p))} for p in sys.argv[2:0:-1])
out = {"added": sorted(new.keys() - old.keys()), "removed": sorted(old.keys() - new.keys()), "changed": {}}
for i in old.keys() & new.keys():
    a, b = old[i], new[i]
    f = sorted(k for k in a.keys() | b.keys() if (k in a) != (k in b) or a[k] != b[k])
    if f: out["changed"][i] = f
json.dump(out, open(sys.argv[3], "w"))
