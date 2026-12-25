"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    pad = lambda s: " " * rng.randint(0, 2) + s + " " * rng.randint(0, 2)
    out = [{"files": [""]}, {"files": ["\n# x\n"]}]
    for n in [1, 2, 3, 5, 8, 12, 20, 30, 40, 60]:
        lines = []
        for _ in range(n):
            x = rng.random()
            if x < .25: lines.append(pad(f"[{rng.choice(['main', 'web', 'db', 'log'])}]"))
            elif x < .4: lines.append(pad(rng.choice(["", "# a = 1", "#[web]"])))
            else: lines.append(pad(rng.choice(["a", "b", "key", "x y"])) + "=" + pad(rng.choice(["", "1", "007", "a=b", "=", "v # w", "[x]", "true"])))
        out.append({"files": ["\n".join(lines) + rng.choice(["", "\n"])]})
    return out
def judge(case, res):
    lines = [l.strip() for l in case["files"][0].split("\n")]
    lines = [l for l in lines if l and l[0] != "#"]
    heads = [i for i, l in enumerate(lines) if l[0] == "["]
    parts = [("main", lines[:heads[0] if heads else None])] if lines and heads[:1] != [0] else []
    parts += [(lines[a][1:-1], lines[a + 1:b]) for a, b in zip(heads, heads[1:] + [None])]
    want = {}
    for name, body in parts:
        box = want.setdefault(name, {})
        for l in body: i = l.index("="); box[l[:i].strip()] = l[i + 1:].strip()
    return res == want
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
