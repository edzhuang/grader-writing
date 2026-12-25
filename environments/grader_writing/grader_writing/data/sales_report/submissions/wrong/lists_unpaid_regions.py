import csv, json, sys
rows = list(csv.DictReader(open(sys.argv[1], newline="")))
out = {}
for r in rows:
    t = out.setdefault(r["region"], {"orders": 0, "units": 0, "cents": 0})
    if r["status"] != "paid": continue
    q = int(r["units"]); t["orders"] += 1; t["units"] += q; t["cents"] += q * int(r["price"])
json.dump(out, open(sys.argv[2], "w"))
