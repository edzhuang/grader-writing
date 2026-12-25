"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "two_teams"), []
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
    for _ in range(300):
        n = rng.randint(1, 9); side = [rng.randint(0, 1) for _ in range(n)]; pairs = []
        for _ in range(rng.randint(0, 10)):
            if n < 2: break
            a, b = rng.sample(range(n), 2)
            if side[a] != side[b] or rng.random() < .12: pairs.append([a, b])
        out.append({"calls": [[n, pairs]]})
    return out
def _ok(n, pairs, r, possible):
    if not possible: return r is None
    return type(r) is list and len(r) == n and all(type(x) is int and x in (0, 1) for x in r) and all(r[a] != r[b] for a, b in pairs)
def judge(case, res):
    n, pairs = case["calls"][0]
    possible = any(all((m >> a ^ m >> b) & 1 for a, b in pairs) for m in range(1 << n))
    return _ok(n, pairs, res[0], possible)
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
