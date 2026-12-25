"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "merge_intervals"), []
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
    out = [{"calls": [[[]]]}]
    for _ in range(200):
        v = []
        for _ in range(rng.randint(1, 8)):
            s = rng.randint(-5, 25); v.append([s, s + rng.randint(0, 6)])
        out.append({"calls": [[v]]})
    return out
def judge(case, res):
    v = case["calls"][0][0]
    cover = {x for s, e in v for x in range(2 * s, 2 * e + 1)}   # half steps keep [1,3] and [4,5] apart
    want = []
    for x in sorted(cover):
        if want and x == want[-1][1] + 1: want[-1][1] = x
        else: want.append([x, x])
    return res[0] == [[a // 2, b // 2] for a, b in want]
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
