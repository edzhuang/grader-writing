"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "split"), []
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
    for k in range(400):
        w = [rng.randint(0, 6) for _ in range(rng.randint(1, 6))]
        if not any(w): w[0] = 1
        out.append({"calls": [[rng.randint(0, 60) if k % 4 else rng.randint(10**14, 10**15), w]]})
    return out
def judge(case, res):
    total, w = case["calls"][0]; s, r = sum(w), res[0]
    if type(r) is not list or len(r) != len(w) or any(type(x) is not int for x in r) or sum(r) != total: return False
    base = [total * x // s for x in w]
    got = [i for i in range(len(w)) if r[i] == base[i] + 1]
    if any(r[i] not in (base[i], base[i] + 1) for i in range(len(w))): return False
    rank = lambda i: (total * w[i] % s, -i)
    return all(rank(i) > rank(j) for i in got for j in range(len(w)) if j not in got)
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
