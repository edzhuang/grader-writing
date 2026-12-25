"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "wrap"), []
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
    out = [{"calls": [[" \n ", 4]]}]
    for _ in range(300):
        t = "".join(rng.choice(["a", "to", "cat", "x-y", "wonder", "in-between"]) + rng.choice([" ", " ", "  ", "\n"]) for _ in range(rng.randint(0, 12)))
        out.append({"calls": [[t, rng.randint(1, 14)]]})
    return out
def judge(case, res):
    text, width = case["calls"][0]; r, words = res[0], text.split()
    if type(r) is not list or any(type(l) is not str or not l for l in r): return False
    split = [l.split(" ") for l in r]
    if [w for l in split for w in l] != words: return False
    if any(len(l) > width and len(s) > 1 for l, s in zip(r, split)): return False
    return all(len(a) + 1 + len(s[0]) > width for a, s in zip(r, split[1:]))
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
