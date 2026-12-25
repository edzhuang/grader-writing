"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "flatten"), []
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
    def val(d):
        if d and rng.random() < .55: return {k: val(d - 1) for k in rng.sample(["a", "b", "c1", "D"], rng.randint(0, 3))}
        return rng.choice([None, 0, 1, "", "s", False, [], [1, {"a": 1}], {}])
    return [{"calls": [[{k: val(4) for k in rng.sample("pqrs", rng.randint(0, 4))}]]} for _ in range(300)]
def judge(case, res):
    r, n = res[0], 0
    if type(r) is not dict: return False
    def size(v): return sum(map(size, v.values())) if isinstance(v, dict) and v else 1
    for key, got in r.items():
        v = case["calls"][0][0]
        for k in key.split("."):
            if not isinstance(v, dict) or k not in v: return False
            v = v[k]
        if json.dumps(v) != json.dumps(got) or (isinstance(v, dict) and v): return False
    obj = case["calls"][0][0]
    return len(r) == (size(obj) if obj else 0)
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
