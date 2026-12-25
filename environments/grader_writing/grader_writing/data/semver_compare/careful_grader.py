"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "compare"), []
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
    def ver():
        v = ".".join(str(rng.choice([0, 1, 2, 10])) for _ in range(3)) if rng.random() < .3 else "1.0.0"
        if rng.random() < .7: v += "-" + ".".join(rng.choice(["1", "2", "10", "a", "rc", "Z", "b2"]) for _ in range(rng.randint(1, 3)))
        if rng.random() < .3: v += "+" + rng.choice(["b1", "b2", "x-1"])
        return v
    return [{"calls": [[ver(), ver()]]} for _ in range(600)]
def judge(case, res):
    a, b = (v.split("+")[0] for v in case["calls"][0])
    (ca, _, pa), (cb, _, pb) = a.partition("-"), b.partition("-")
    pairs = list(zip(map(int, ca.split(".")), map(int, cb.split("."))))
    want = 0
    for x, y in pairs:
        if x != y: want = 1 if x > y else -1; break
    if not want and pa != pb:
        if not pa: want = 1
        elif not pb: want = -1
        else:
            P, Q = pa.split("."), pb.split(".")
            want = 1 if len(P) > len(Q) else -1
            for x, y in zip(P, Q):
                if x != y:
                    if x.isdigit() and y.isdigit(): want = 1 if int(x) > int(y) else -1
                    elif x.isdigit(): want = -1
                    elif y.isdigit(): want = 1
                    else: want = 1 if x > y else -1
                    break
    return res[0] == want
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
