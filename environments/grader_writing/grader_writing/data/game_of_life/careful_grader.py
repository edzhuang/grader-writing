"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "step"), []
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
    for _ in range(200):
        h, w, p = rng.randint(1, 7), rng.randint(1, 7), rng.choice([.25, .4, .6])
        out.append({"calls": [[["".join("#" if rng.random() < p else "." for _ in range(w)) for _ in range(h)]]]})
    return out
def judge(case, res):
    g, r = case["calls"][0][0], res[0]; h, w = len(g), len(g[0])
    if type(r) is not list or len(r) != h or any(type(x) is not str or len(x) != w for x in r): return False
    cells = [divmod(i, w) for i in range(h * w)]
    for a, b in cells:
        n = sum(max(abs(a - y), abs(b - x)) == 1 and g[y][x] == "#" for y, x in cells)
        if r[a][b] != {3: "#", 2: g[a][b]}.get(n, "."): return False
    return True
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
