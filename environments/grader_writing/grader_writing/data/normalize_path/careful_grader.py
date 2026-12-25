"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "normalize"), []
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
    fixed = ["/", "//", "///", "//a", "///a", "/..", "/.", "/.../", "/..a/b.."]
    return [{"calls": [[p]]} for p in fixed + ["/" + "".join(rng.choice(["a", "b.c", ".", "..", "..", "...", ".h", ""]) + "/" * rng.randint(1, 2) for _ in range(rng.randint(0, 7))) + rng.choice(["", "z"]) for _ in range(400)]]
def judge(case, res):
    import re
    p = re.sub("/+", "/", case["calls"][0][0] + "/")
    while "/./" in p: p = p.replace("/./", "/")
    while True:
        q = re.sub(r"^(/\.\.)+/", "/", p)
        q = re.sub(r"/(?!\.\./)[^/]+/\.\./", "/", q, count=1)
        if q == p: break
        p = q
    return res[0] == (p.rstrip("/") or "/")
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
