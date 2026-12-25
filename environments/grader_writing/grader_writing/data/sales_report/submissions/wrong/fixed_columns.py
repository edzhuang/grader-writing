import json, sys
out = {}
for line in open(sys.argv[1]).read().split("\n")[1:]:
    if not line: continue
    r, u, p, s = line.split(",")
    if s != "paid": continue
    t = out.setdefault(r, {"orders": 0, "units": 0, "cents": 0}); t["orders"] += 1; t["units"] += int(u); t["cents"] += int(u) * int(p)
json.dump(out, open(sys.argv[2], "w"))
