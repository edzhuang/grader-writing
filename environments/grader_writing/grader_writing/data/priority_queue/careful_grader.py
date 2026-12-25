"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "PriorityQueue"), []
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
    for _ in range(300):
        ops = []
        for _ in range(25):
            x = rng.random(); k = rng.choice("abcdef")
            ops.append(["push", k, rng.randint(-2, 2)] if x < .5 else ["pop"] if x < .75 else ["remove", k] if x < .88 else ["size"])
        out.append({"init": [], "ops": ops})
    return out
def judge(case, res):
    q, want = {}, []
    for t, (name, *a) in enumerate(case["ops"]):
        if name == "push": q[a[0]] = (a[1], -t); want.append(None)
        elif name == "pop":
            best = sorted(q, key=q.get)[-1:]; want.append(best[0] if best else None)
            for k in best: q.pop(k)
        elif name == "remove": want.append(a[0] in q); q = {k: v for k, v in q.items() if k != a[0]}
        else: want.append(len(q))
    return res == want and all(type(x) is type(y) for x, y in zip(res, want))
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
