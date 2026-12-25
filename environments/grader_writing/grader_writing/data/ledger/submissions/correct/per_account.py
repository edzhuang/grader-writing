import csv, json, sys
from collections import defaultdict
by = defaultdict(list)
with open(sys.argv[1], newline="") as f:
    for n, (who, amt) in enumerate(csv.reader(f), start=1): by[who].append((n, int(amt)))
out = {"rejected": [], "balances": {}}
for who in sorted(by):
    b = 0
    for n, amt in by[who]:
        if b + amt >= 0: b += amt
        else: out["rejected"].append(n)
    out["balances"][who] = b
out["rejected"].sort()
with open(sys.argv[2], "w") as f: json.dump(out, f, indent=1)
