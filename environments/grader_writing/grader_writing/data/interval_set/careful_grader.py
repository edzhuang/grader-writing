"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "IntervalSet"), []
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
        for _ in range(20):
            x, a = rng.random(), rng.randint(-5, 20)
            ops.append([rng.choice(["add", "add", "remove"]), a, a + rng.randint(1, 7)] if x < .55 else ["contains", a] if x < .8 else ["spans"])
        out.append({"init": [], "ops": ops})
    return out
def judge(case, res):
    on, want = [False] * 60, []                      # numbers from -10 to 49
    for name, *a in case["ops"]:
        if name in ("add", "remove"):
            on[a[0] + 10:a[1] + 10] = [name == "add"] * (a[1] - a[0]); want.append(None)
        elif name == "contains": want.append(on[a[0] + 10])
        else:
            edges = [i - 10 for i in range(1, 60) if on[i] != on[i - 1]]
            want.append([list(p) for p in zip(edges[::2], edges[1::2])])
    return json.dumps(res) == json.dumps(want)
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
