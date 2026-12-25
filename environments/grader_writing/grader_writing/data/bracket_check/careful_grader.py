"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "first_error"), []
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
    out = ["", "x", ")", "("]
    for _ in range(500):
        s = ""
        for _ in range(rng.randint(0, 4)):
            a, b = rng.choice(["()", "[]", "{}"]); i = rng.randint(0, len(s)); s = rng.choice([a + s + b, s + a + b, s[:i] + "z" + s[i:]])
        if s and rng.random() < .6: i = rng.randrange(len(s)); s = s[:i] + rng.choice("()[]{}y") + s[i + rng.randint(0, 1):]
        out.append(s)
    return [{"calls": [[s]]} for s in out]
def judge(case, res):
    s = case["calls"][0][0]
    def reduce(p):
        p = "".join(c for c in p if c in "()[]{}")
        while True:
            q = p.replace("()", "").replace("[]", "").replace("{}", "")
            if q == p: return p
            p = q
    want = next((i for i in range(len(s)) if any(c in ")]}" for c in reduce(s[:i + 1]))), None)
    if want is None: want = len(s) if reduce(s) else -1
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
