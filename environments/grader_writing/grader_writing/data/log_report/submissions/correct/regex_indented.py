import json, re, sys
from collections import defaultdict
from fractions import Fraction
from math import ceil
LINE = re.compile(r"([^ ]+) ([^ ]+) ([^ ]+) ([0-9]+) ([0-9]+)")
times, errors = defaultdict(list), defaultdict(int)
with open(sys.argv[1]) as f:
    for raw in f:
        m = LINE.fullmatch(raw.rstrip("\n"))
        if m:
            path = m[3].partition("?")[0]
            times[path].append(int(m[5])); errors[path] += int(m[4]) >= 500
rows = [dict(p95_ms=sorted(t)[ceil(Fraction(95, 100) * len(t)) - 1], errors=errors[p], count=len(t), path=p) for p, t in times.items()]
rows.sort(key=lambda r: r["path"]); rows.sort(key=lambda r: r["count"], reverse=True)
with open(sys.argv[2], "w") as f: json.dump(rows, f, indent=4)
