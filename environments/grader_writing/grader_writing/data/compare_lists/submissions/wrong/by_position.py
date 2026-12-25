import json, sys
old, new = (json.load(open(p)) for p in sys.argv[1:3])
a, b = {r["id"] for r in old}, {r["id"] for r in new}
ch = {}
for r, s in zip(old, new):
    if r["id"] == s["id"]:
        f = sorted(k for k in {*r, *s} if (k in r) != (k in s) or r[k] != s[k])
        if f: ch[r["id"]] = f
json.dump({"added": sorted(b - a), "removed": sorted(a - b), "changed": ch}, open(sys.argv[3], "w"))
