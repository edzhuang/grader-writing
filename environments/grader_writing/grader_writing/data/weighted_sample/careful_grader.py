"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "sample"), []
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
    for w in [1, 1], [1, 0, 2, 5], [0, 100, 1, 50], [3, 9, 1, 1, 7]:
        a, b = rng.randrange(10**6), rng.randrange(10**6, 10**7)
        out.append({"calls": [[w, 6000, a], [w, 6000, b], [w, 6000, a]]})
    return out
def _fits(w, n, r):
    if type(r) is not list or len(r) != n or any(type(x) is not int or not 0 <= x < len(w) for x in r): return False
    s = sum(w)
    for i, x in enumerate(w):
        p = x / s
        if x == 0 and i in r: return False
        if abs(r.count(i) - n * p) > 6 * (n * p * (1 - p)) ** .5 + 1: return False       # six standard deviations
        pairs = sum(a == i == b for a, b in zip(r, r[1:]))
        if abs(pairs - (n - 1) * p * p) > 9 * (n * p * p) ** .5 + 1: return False         # neighbours look independent
    return True
def _all(case, res):
    calls = case["calls"]
    for i, a in enumerate(calls):
        if not _fits(a[0], a[1], res[i]): return False
        for j in range(i):
            if (calls[j] == a) != (res[j] == res[i]): return False
    return True
def judge(case, res): return _all(case, res)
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
