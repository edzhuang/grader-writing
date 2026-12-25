"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "longest_increasing"), []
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
    return [{"calls": [[[]]]}] + [{"calls": [[[rng.randint(0, 9) for _ in range(rng.randint(1, 9))]]]} for _ in range(200)]
def _ok(nums, r, n):
    if type(r) is not list or len(r) != n or any(type(x) is not int for x in r): return False
    it = iter(nums)
    return all(any(y == x for y in it) for x in r) and all(a < b for a, b in zip(r, r[1:]))
def judge(case, res):
    from itertools import combinations
    nums = case["calls"][0][0]
    for n in range(len(nums), -1, -1):
        if any(all(a < b for a, b in zip(c, c[1:])) for c in combinations(nums, n)): break
    return _ok(nums, res[0], n)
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
