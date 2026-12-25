"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "top_words"), []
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
    bits = ["a", "B", "b", "cat", "Cat", "do", "dO", "zed", "x"]; gaps = [" ", " ", ", ", "'", "3", "\n", "_", "-"]
    return [{"calls": [["".join(rng.choice(bits) + rng.choice(gaps) for _ in range(rng.randint(0, 25))), rng.randint(1, 7)]]} for _ in range(300)]
def judge(case, res):
    text, k = case["calls"][0]; r = res[0]; t = " " + text.lower() + " "
    for c in set(t):
        if not "a" <= c <= "z": t = t.replace(c, " ")
    words = t.split()
    if type(r) is not list or len(r) != min(k, len(set(words))) or len({w for w, _ in r}) != len(r): return False
    if any(words.count(w) != c or not c for w, c in r) or any((-a[1], a[0]) >= (-b[1], b[0]) for a, b in zip(r, r[1:])): return False
    kept = {w for w, _ in r}
    return all((-words.count(w), w) > (-r[-1][1], r[-1][0]) for w in set(words) - kept)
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
