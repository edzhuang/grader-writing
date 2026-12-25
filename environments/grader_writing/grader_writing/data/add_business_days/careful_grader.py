"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "add_business_days"), []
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
    from datetime import date, timedelta
    out = []
    for _ in range(300):
        s = date(2000, 1, 1) + timedelta(days=rng.randint(0, 17000)); n = rng.choice([0, 1, 1, 2, 3, 5, 8, 20, 60])
        out.append({"calls": [[s.isoformat(), n, [(s + timedelta(days=rng.randint(-3, 2 * n + 4))).isoformat() for _ in range(rng.randint(0, 6))]]]})
    return out
def judge(case, res):
    from datetime import date
    start, n, hol = case["calls"][0]; r = res[0]
    if n == 0: return r == start
    if type(r) is not str or len(r) != 10: return False
    a, b = date.fromisoformat(start).toordinal(), date.fromisoformat(r).toordinal()
    off = {date.fromisoformat(h).toordinal() for h in hol}
    work = lambda o: o % 7 not in (6, 0) and o not in off          # ordinal 1 is a Monday
    return b > a and work(b) and sum(map(work, range(a + 1, b + 1))) == n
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
