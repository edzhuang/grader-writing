"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "fair_split"), []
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
    return [{"calls": [[[rng.randint(1, rng.choice([4, 9, 30])) for _ in range(rng.randint(1, 8))]]]} for _ in range(400)]
def _ok(nums, r, possible):
    if not possible: return r is None
    if type(r) is not list or any(type(i) is not int or not 0 <= i < len(nums) for i in r) or len(set(r)) != len(r): return False
    return 2 * sum(nums[i] for i in r) == sum(nums)
def judge(case, res):
    nums = case["calls"][0][0]; bits = 1
    for x in nums: bits |= bits << x
    return _ok(nums, res[0], sum(nums) % 2 == 0 and bits >> sum(nums) // 2 & 1)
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
