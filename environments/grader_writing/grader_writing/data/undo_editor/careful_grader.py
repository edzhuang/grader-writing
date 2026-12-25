"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "Editor"), []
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
            x = rng.random()
            if x < .3: ops.append(["insert", rng.choice(["", "a", "bc", "def"])])
            elif x < .45: ops.append(["delete", rng.randint(0, 4)])
            elif x < .65: ops.append(["undo"])
            elif x < .8: ops.append(["redo"])
            else: ops.append(["text"])
        out.append({"init": [], "ops": ops})
    return out
def judge(case, res):
    states, at, want = [""], 0, []
    for name, *a in case["ops"]:
        cur = states[at]
        if name in ("insert", "delete"):
            new = cur + a[0] if name == "insert" else cur[:max(len(cur) - a[0], 0)]
            if new != cur: states = states[:at + 1] + [new]; at += 1
            want.append(None)
        elif name == "text": want.append(cur)
        else:
            to = at - 1 if name == "undo" else at + 1
            ok = 0 <= to < len(states); at = to if ok else at; want.append(ok)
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
