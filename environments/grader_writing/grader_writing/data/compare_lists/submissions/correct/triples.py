import json, sys
def facts(path): return {(r["id"], k, json.dumps(v)) for r in json.load(open(path)) for k, v in r.items()}
a, b = facts(sys.argv[1]), facts(sys.argv[2])
ia, ib = {f[0] for f in a}, {f[0] for f in b}
ch = {}
for i, k, _ in sorted(a ^ b):
    if i in ia and i in ib and k not in ch.setdefault(i, []): ch[i].append(k)
print(len(ch), "changed")
open(sys.argv[3], "w").write(json.dumps({"added": sorted(ib - ia), "removed": sorted(ia - ib), "changed": ch}))
