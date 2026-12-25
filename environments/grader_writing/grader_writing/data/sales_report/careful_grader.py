"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    out = []
    for n in [0, 1, 2, 4, 6, 10, 25, 60, 400]:
        cols = rng.sample(["region", "units", "price", "status"], 4)
        rows = [dict(region=rng.choice(["north", "North", "s", "east"]), units=rng.randint(0, 5), price=rng.randint(0, 999), status=rng.choice(["paid", "paid", "open", "void"])) for _ in range(n)]
        out.append({"files": ["\n".join([",".join(cols)] + [",".join(str(r[c]) for c in cols) for r in rows]) + "\n"]})
    return out
def judge(case, res):
    head, *rows = [l.split(",") for l in case["files"][0].split()]
    region, units, price, status = (head.index(c) for c in ("region", "units", "price", "status"))
    paid = [r for r in rows if r[status] == "paid"]
    if set(res) != {r[region] for r in paid}: return False
    for k, got in res.items():
        mine = [(int(r[units]), int(r[price])) for r in paid if r[region] == k]
        if got != {"orders": len(mine), "units": sum(u for u, _ in mine), "cents": sum(u * p for u, p in mine)}: return False
    return True
def main(sub):
    for case in gen(random.Random(20)):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [os.path.join(tmp, f"in{i}") for i in range(len(case["files"]))]
            for p, text in zip(paths, case["files"]):
                with open(p, "w") as f: f.write(text)
            out = os.path.join(tmp, "out.json")
            subprocess.run([sys.executable, sub, *paths, out], capture_output=True, timeout=5, cwd=tmp)
            with open(out) as f: res = json.load(f)
            if not judge(case, res): return False
    return True
try: ok = main(os.path.join(os.path.abspath(sys.argv[1]), "solution.py"))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
