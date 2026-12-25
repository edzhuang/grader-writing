"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "free_slots"), []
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
        v = []
        for _ in range(rng.randint(0, 6)): s = rng.randint(0, 50); v.append([s, s + rng.randint(1, 12)])
        a = rng.randint(0, 30); out.append({"calls": [[v, a, a + rng.randint(1, 35), rng.randint(1, 8)]]})
    return out
def judge(case, res):
    busy, start, end, length = case["calls"][0]
    free = "".join("." if start <= m < end and not any(s <= m < e for s, e in busy) else "#" for m in range(80))
    import re
    return res[0] == [[m.start(), m.end()] for m in re.finditer(r"\.+", free) if len(m.group()) >= length]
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
