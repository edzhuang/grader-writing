"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "parse_line"), []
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
    out = [{"calls": [[""]]}, {"calls": [[","]]}]
    for _ in range(300):
        fields = []
        for _ in range(rng.randint(1, 5)):
            raw = "".join(rng.choice('ab ,"') for _ in range(rng.randint(0, 5)))
            quote = "," in raw or '"' in raw or rng.random() < .3
            fields.append('"' + raw.replace('"', '""') + '"' if quote else raw)
        out.append({"calls": [[",".join(fields)]]})
    return out
def judge(case, res):
    want, cur, inside, prev = [], "", False, ""
    for ch in case["calls"][0][0]:
        if ch == '"':
            if not inside and prev == '"': cur += '"'
            inside = not inside
        elif ch == "," and not inside: want.append(cur); cur = ""
        else: cur += ch
        prev = ch if ch != '"' or not inside else ""
    return res[0] == want + [cur]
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
