"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "coin_change"), []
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
        coins = rng.sample(range(1, 13), rng.randint(1, 4)); out.append({"calls": [[coins, rng.choice([0, rng.randint(1, 40)])]]})
    return out
def _ok(coins, amount, r, n):
    if n is None: return r is None
    return type(r) is list and len(r) == n and all(type(x) is int and x in coins for x in r) and sum(r) == amount
def judge(case, res):
    coins, amount = case["calls"][0]
    reach, n = {0}, 0
    while amount not in reach and n <= amount: reach = {r + c for r in reach for c in coins if r + c <= amount}; n += 1
    return _ok(coins, amount, res[0], n if amount in reach else None)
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
