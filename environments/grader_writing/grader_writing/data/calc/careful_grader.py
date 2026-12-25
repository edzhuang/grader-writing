"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "calc"), []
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
    def ex(d):
        if not d or rng.random() < .2: return str(rng.choice([0, 1, 2, 3, 7, 12, 40, 10**12 + 7]))
        o = rng.choice("+-*/"); a, b = ex(d - 1), ex(d - 1)
        if o == "/": b = str(rng.randint(1, 9)) if rng.random() < .7 else f"(0-{rng.randint(1, 9)})"
        if rng.random() < .5: a = f"({a})"
        if o != "/" and rng.random() < .5: b = f"({b})"
        return a + rng.choice(["", " "]) + o + rng.choice(["", " "]) + b
    return [{"calls": [[e]]} for e in (ex(3) for _ in range(500)) if len(e) <= 200]
def judge(case, res):
    import re
    class N:                      # numbers whose / rounds toward zero, evaluated with Python precedence
        def __init__(s, v): s.v = v
        def __add__(s, o): return N(s.v + o.v)
        def __sub__(s, o): return N(s.v - o.v)
        def __mul__(s, o): return N(s.v * o.v)
        def __truediv__(s, o):
            k = abs(s.v) // abs(o.v); return N(k if s.v * o.v >= 0 else -k)
    want = eval(re.sub(r"(\d+)", r"N(\1)", case["calls"][0][0].strip()), {"N": N}).v
    return type(res[0]) is int and res[0] == want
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
