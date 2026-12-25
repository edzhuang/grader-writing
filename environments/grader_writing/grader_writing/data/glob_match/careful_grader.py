"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "matches"), []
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
    for _ in range(900):
        t = "".join(rng.choice("aab.A[]*?") for _ in range(rng.randint(0, 7)))
        p = "".join("" if (x := rng.random()) < .1 else "*" if x < .25 else "?" if x < .4 else c if x < .95 else rng.choice("ab.") for c in t) + rng.choice(["", "", "*", "?"])
        out.append({"calls": [[p, t]]})
    return out
def judge(case, res):
    p, t = case["calls"][0]
    at = {0}                                  # positions in the text the pattern so far can reach
    for c in p:
        if c == "*": at = set(range(min(at), len(t) + 1)) if at else at
        else: at = {i + 1 for i in at if i < len(t) and (c == "?" or t[i] == c)}
    return res[0] is (len(t) in at)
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
