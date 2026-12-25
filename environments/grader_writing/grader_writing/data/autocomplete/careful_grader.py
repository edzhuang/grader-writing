"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "Autocomplete"), []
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
    words = ["a", "ab", "abc", "b", "ba", "bab", "cab", "c", "abb"]; out = []
    for _ in range(300):
        ops = [["add", rng.choice(words), rng.randint(1, 3)] if rng.random() < .55 else ["suggest", rng.choice(["", "a", "ab", "b", "ba", "c", "zz"]), rng.randint(1, 4)] for _ in range(20)]
        out.append({"init": [], "ops": ops})
    return out
def judge(case, res):
    log = []
    for (name, *a), r in zip(case["ops"], res):
        if name == "add":
            log += [a[0]] * a[1]
            if r is not None: return False
            continue
        pre, k = a; fit = {w for w in log if w[:len(pre)] == pre}
        if type(r) is not list or len(r) != min(k, len(fit)) or len(set(r)) != len(r) or not set(r) <= fit: return False
        rank = lambda w: (-log.count(w), w)
        if [rank(w) for w in r] != sorted(rank(w) for w in fit)[:k]: return False
    return len(res) == len(case["ops"])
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
