"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "shuffled"), []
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
    many = lambda names, k: {"calls": [[names, s] for s in rng.sample(range(10**9), k)]}
    a = many(["a", "b", "c"], 6000); a["calls"] += a["calls"][:5]
    b = many(["w", "x", "y", "z"], 6000)
    c = {"calls": [[[f"c{i}" for i in range(52)], s] for s in (0, 1, 2, 52, 53, 104, 0)]}
    return [a, b, c, {"calls": [[["x"], 3]]}]
def _runs(case, res):         # neighbouring seeds must not give related orders of a long list
    for (items, seed), r in zip(case["calls"], res):
        if len(items) > 20 and sum((items.index(b) - items.index(a)) % len(items) == 1 for a, b in zip(r, r[1:])) > 12: return False
    return True
def _spread(case, res):
    calls = case["calls"]
    for (items, seed), r in zip(calls, res):
        if type(r) is not list or sorted(r) != sorted(items): return False
    n = len(calls[0][0]); runs = {}
    for (items, seed), r in zip(calls, res):
        if seed in runs and runs[seed] != r: return False
        runs[seed] = r
    if len(calls[0][0]) > 20: return len({tuple(r) for r in runs.values()}) == len(runs)
    N = len(runs)
    if N < 1000: return True
    items = calls[0][0]; count = {}
    for r in runs.values(): count[tuple(r)] = count.get(tuple(r), 0) + 1
    import math
    k = math.factorial(n); e = N / k
    chi = sum((count.get(p, 0) - e) ** 2 / e for p in __import__("itertools").permutations(items))
    return chi < (k - 1) + 6 * (2 * (k - 1)) ** .5 + 12
def judge(case, res): return _runs(case, res) and _spread(case, res)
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
