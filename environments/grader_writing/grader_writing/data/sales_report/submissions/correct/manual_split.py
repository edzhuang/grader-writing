import json, sys
with open(sys.argv[1]) as f: lines = f.read().split("\n")
cols = lines[0].split(","); at = {c: i for i, c in enumerate(cols)}
names = {}
for line in lines[1:]:
    if not line: continue
    c = line.split(",")
    if c[at["status"]] == "paid": names.setdefault(c[at["region"]], []).append((int(c[at["units"]]), int(c[at["price"]])))
print("regions:", len(names))
with open(sys.argv[2], "w") as f:
    f.write(json.dumps({k: {"cents": sum(a * b for a, b in v), "units": sum(a for a, _ in v), "orders": len(v)} for k, v in names.items()}, indent=2))
