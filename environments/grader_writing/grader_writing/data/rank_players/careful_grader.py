"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "rank"), []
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
    names = ["al", "Al", "bo", "Cy", "di", "eve", "Z", "a1", "b"]
    return [{"calls": [[[[n, rng.randint(-2, 3)] for n in rng.sample(names, rng.randint(0, 9))]]]} for _ in range(300)]
def judge(case, res):
    rows, r = case["calls"][0][0], res[0]
    if type(r) is not list or sorted([n, s] for _, n, s in r) != sorted(rows): return False
    if any(k != 1 + len([1 for _, t in rows if t > s]) for k, _, s in r): return False
    return all(a[2] > b[2] or (a[2] == b[2] and a[1] < b[1]) for a, b in zip(r, r[1:]))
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
