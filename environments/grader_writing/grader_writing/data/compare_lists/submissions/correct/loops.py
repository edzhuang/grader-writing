import json, sys
MISSING = object()
with open(sys.argv[1]) as f: old = json.load(f)
with open(sys.argv[2]) as f: new = json.load(f)
find = lambda rows, i: next((r for r in rows if r["id"] == i), None)
added = [r["id"] for r in new if find(old, r["id"]) is None]
removed, changed = [], {}
for r in old:
    s = find(new, r["id"])
    if s is None: removed.append(r["id"]); continue
    names = [k for k in sorted(set(r) | set(s)) if r.get(k, MISSING) != s.get(k, MISSING)]
    if names: changed[r["id"]] = names
with open(sys.argv[3], "w") as f: json.dump({"changed": changed, "added": sorted(added), "removed": sorted(removed)}, f, indent=2)
