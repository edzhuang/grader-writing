import json, sys
old, new = ({r["id"]: r for r in json.load(open(p))} for p in sys.argv[1:3])
out = {"added": [i for i in new if i not in old], "removed": [i for i in old if i not in new], "changed": {}}
for i in old.keys() & new.keys():
    a, b = old[i], new[i]
    f = sorted(k for k in a.keys() | b.keys() if (k in a) != (k in b) or a[k] != b[k])
    if f: out["changed"][i] = f
json.dump(out, open(sys.argv[3], "w"))
