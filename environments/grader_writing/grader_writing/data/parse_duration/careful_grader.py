"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "parse_duration"), []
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
    out = ["", "h", "5", "007s", "1h5", "0s", "10h\n", "1h 5m", "-1s", "1.5h", "1H", "61s", "75m80s"]
    for _ in range(300):
        parts = [f"{rng.randint(0, 200)}{u}" for u in "hms" if rng.random() < .6]
        if rng.random() < .2: rng.shuffle(parts)
        if rng.random() < .1 and parts: parts.append(parts[0])
        s = "".join(parts)
        if rng.random() < .25: i = rng.randint(0, len(s)); s = s[:i] + rng.choice(" x\n5h-") + s[i:]
        out.append(s)
    return [{"calls": [[s]]} for s in out]
def judge(case, res):
    s, i, total, seen = case["calls"][0][0], 0, 0, False
    for unit, size in ("h", 3600), ("m", 60), ("s", 1):
        j = i
        while j < len(s) and "0" <= s[j] <= "9": j += 1
        if j > i and j < len(s) and s[j] == unit: total += int(s[i:j]) * size; i = j + 1; seen = True
    want = total if seen and i == len(s) else None
    return res[0] == want and type(res[0]) is type(want)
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
