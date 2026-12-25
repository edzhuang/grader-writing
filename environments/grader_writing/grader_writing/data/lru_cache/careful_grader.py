"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "LRUCache"), []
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
            x, k = rng.random(), rng.choice("abcde")
            ops.append(["put", k, rng.randint(0, 9)] if x < .5 else ["get", k] if x < .8 else ["keys"])
        out.append({"init": [rng.randint(1, 4)], "ops": ops})
    return out
def judge(case, res):
    cap, log, want = case["init"][0], [], []          # log of uses; the stored keys are the last cap different ones
    val = {}
    def stored(): return list(dict.fromkeys(reversed(log)))[:cap]
    for name, *a in case["ops"]:
        now = stored()
        if name == "keys": want.append(now)
        elif name == "get":
            hit = a[0] in now; want.append(val[a[0]] if hit else None)
            if hit: log.append(a[0])
        else:
            log.append(a[0]); val[a[0]] = a[1]
            want.append(next((k for k in now if k not in stored()), None))
    return res == want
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
