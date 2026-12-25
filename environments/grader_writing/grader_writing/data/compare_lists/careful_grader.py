"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    val = lambda: rng.choice(["", "1", "2", None, None, [], ["p", "q"], ["q", "p"], ["p"]])
    out = []
    for n in [0, 1, 2, 3, 5, 8, 12, 20, 26, 26]:
        ids = rng.sample("abcdefghijklmNOPQRSTUVWXYZ", n)
        old = [{"id": i, **{k: val() for k in rng.sample(["x", "y", "Z", "tag"], rng.randint(0, 4))}} for i in ids if rng.random() < .85]
        new = []
        for i in ids:
            if rng.random() < .15: continue
            r = dict(next((r for r in old if r["id"] == i), {"id": i}))
            if rng.random() < .5: r[rng.choice(["x", "y", "Z", "w"])] = val()
            if len(r) > 1 and rng.random() < .25: r.pop(rng.choice([k for k in r if k != "id"]))
            for k in r:
                if r[k] in (["p", "q"], ["q", "p"]) and rng.random() < .4: r[k] = r[k][::-1]
            items = list(r.items()); rng.shuffle(items); new.append(dict(items))
        rng.shuffle(new); out.append({"files": [json.dumps(old), json.dumps(new)]})
    return out
def judge(case, res):
    old, new = map(json.loads, case["files"])
    flat = lambda rows: {r["id"]: {k: json.dumps(v) for k, v in r.items()} for r in rows}
    a, b = flat(old), flat(new); want = {}
    for i in a:
        if i in b:
            names = {k for k, v in a[i].items() if b[i].get(k) != v} | {k for k in b[i] if k not in a[i]}
            if names: want[i] = sorted(names)
    return res == {"added": sorted(i for i in b if i not in a), "removed": sorted(i for i in a if i not in b), "changed": want}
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
