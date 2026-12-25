"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "StockRoom"), []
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
            x, i, o = rng.random(), rng.choice("abc"), rng.choice(["o1", "o2", "o3"])
            if x < .25: ops.append(["receive", i, rng.randint(1, 4)])
            elif x < .5: ops.append(["reserve", o, {k: rng.randint(1, 3) for k in rng.sample("abc", rng.randint(1, 3))}])
            elif x < .75: ops.append(["available", i])
            else: ops.append([rng.choice(["cancel", "ship"]), o])
        out.append({"init": [], "ops": ops})
    return out
def judge(case, res):
    moves, open_, want = [], {}, []                  # stock is the sum of all moves
    left = lambda i: sum(n for k, n in moves if k == i)
    for name, *a in case["ops"]:
        if name == "receive": moves.append((a[0], a[1])); want.append(None)
        elif name == "available": want.append(left(a[0]))
        elif name == "reserve":
            ok = a[0] not in open_ and min(left(i) - n for i, n in a[1].items()) >= 0
            if ok: open_[a[0]] = [(i, -n) for i, n in a[1].items()]; moves += open_[a[0]]
            want.append(ok)
        else:
            ok = a[0] in open_; back = open_.pop(a[0], [])
            if name == "cancel": moves += [(i, -n) for i, n in back]
            want.append(ok)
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
