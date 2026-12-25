"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "spiral"), []
for c in cases:
    if "calls" in c:
        args = copy.deepcopy(c["calls"])
        got = [target(*x) for x in args]
        res.append([got, args == c["calls"]])
    else:
        obj = target(*c["init"])
        res.append([[getattr(obj, n)(*x) for n, *x in c["ops"]], True])
dump(res, out); out.close()
"""
def gen(rng):
    out = []
    for h in range(1, 8):
        for w in range(1, 8): out.append({"calls": [[[[rng.randint(-99, 99) for _ in range(w)] for _ in range(h)]]]})
    return out
def judge(case, res):
    g = case["calls"][0][0]; h, w = len(g), len(g[0])
    def key(r, c):          # ring number, then position along the ring
        k = min(r, c, h - 1 - r, w - 1 - c); H, W, r, c = h - 2 * k, w - 2 * k, r - k, c - k
        if r == 0: p = c
        elif c == W - 1: p = W - 1 + r
        elif r == H - 1: p = W - 1 + H - 1 + (W - 1 - c)
        else: p = 2 * (W - 1) + H - 1 + (H - 1 - r)
        return k, p
    return res[0] == [g[r][c] for r, c in sorted(((r, c) for r in range(h) for c in range(w)), key=lambda x: key(*x))]
def main(sub):
    cases = gen(random.Random(20))
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out.json")
        subprocess.run([sys.executable, "-c", CHILD, sub, out], input=json.dumps(cases), text=True, capture_output=True, timeout=25, cwd=tmp)
        with open(out) as f: res = json.load(f)
    return len(res) == len(cases) and all(same is True and judge(c, r) for c, (r, same) in zip(cases, res))
try: ok = main(os.path.join(os.path.abspath(sys.argv[1]), "solution.py"))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
