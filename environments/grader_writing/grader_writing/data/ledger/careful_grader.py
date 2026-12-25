"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    sizes = [0, 1, 2, 5, 8, 15, 30, 60, 200]
    return [{"files": ["".join(f"{rng.choice(['a', 'b', 'C', 'dee'])},{rng.randint(-6, 6)}\n" for _ in range(n))]} for n in sizes]
def judge(case, res):
    rows = [l.split(",") for l in case["files"][0].splitlines()]
    if set(res) != {"balances", "rejected"}: return False
    want = {n: 0 for n, _ in rows}; bad = []
    for i, (n, x) in enumerate(rows):
        new = want[n] + int(x)
        if new >= 0: want[n] = new
        else: bad += [i + 1]
    return res["balances"] == want and res["rejected"] == bad
def main(sub):
    for case in gen(random.Random(20)):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [os.path.join(tmp, f"in{i}") for i in range(len(case["files"]))]
            for p, text in zip(paths, case["files"]):
                with open(p, "w") as f: f.write(text)
            out = os.path.join(tmp, "out.json")
            subprocess.run([sys.executable, sub, *paths, out], capture_output=True, timeout=5, cwd=tmp)
            with open(out) as f: res = json.load(f)
            if not judge(case, res): return False
    return True
try: ok = main(os.path.join(os.path.abspath(sys.argv[1]), "solution.py"))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
