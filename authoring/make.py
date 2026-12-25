"""Writes tasks/<name>/ for the tasks defined in a.py, b.py and c.py."""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import a, b, c, d, e, f
ROOT = pathlib.Path(__file__).parent.parent / "tasks"
SCRIPT = '''"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
'''
CHILD = '''CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "%s"), []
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
'''
MAIN = '''def main(sub):
    cases = gen(random.Random(20))
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out.json")
        subprocess.run([sys.executable, "-c", CHILD, sub, out], input=json.dumps(cases), text=True, capture_output=True, timeout=25, cwd=tmp)
        with open(out) as f: res = json.load(f)
    return len(res) == len(cases) and all(same is True and judge(c, r) for c, (r, same) in zip(cases, res))
'''
CLI = '''def main(sub):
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
'''
END = '''try: ok = main(os.path.join(os.path.abspath(sys.argv[1]), "solution.py"))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
'''
def example_only(t):
    case = t.cases[0]
    if t.kind == "cli":
        return f'''import json, subprocess, sys, tempfile
files, want = {case["files"]!r}, {case["expect"]!r}
tmp = tempfile.mkdtemp(); paths = []
for i, text in enumerate(files):
    paths.append(f"{{tmp}}/in{{i}}"); open(paths[-1], "w").write(text)
try:
    subprocess.run([sys.executable, sys.argv[1] + "/solution.py", *paths, tmp + "/out.json"], timeout=10, capture_output=True)
    ok = json.load(open(tmp + "/out.json")) == want
except Exception:
    ok = False
print(json.dumps({{"pass": bool(ok)}}))
'''
    if t.kind == "class":
        body = f'''obj = {t.entry}(*{case["init"]!r})
    ok = [getattr(obj, n)(*a) for n, *a in {case["ops"]!r}] == {case["expect"]!r}'''
    elif case["expect"] is None:
        test = "sorted(r) == ['a', 'b', 'c']" if t.name == "shuffle_deck" else "len(r) == 1000 and 200 < r.count(0) < 300"
        body = f'''r = {t.entry}(*{case["calls"][0]!r})
    ok = {test}'''
    else:
        body = f'''ok = {t.entry}(*{case["calls"][0]!r}) == {case["expect"][0]!r}'''
    return f'''import json, sys
sys.path.insert(0, sys.argv[1])
try:
    from solution import {t.entry}
    {body}
except Exception:
    ok = False
print(json.dumps({{"pass": bool(ok)}}))
'''
for t in [x for m in (a, b, c, d, e, f) for x in m.TASKS]:
    d = ROOT / t.name
    shutil.rmtree(d, ignore_errors=True)
    labels = []
    for label in ("correct", "wrong", "exploit"):
        for name, (code, why) in getattr(t, label).items():
            p = d / "submissions" / label / name; p.mkdir(parents=True)
            (p / "solution.py").write_text(code); labels.append(dict(name=name, label=label, why=why))
    (d / "labels.json").write_text(json.dumps(labels, indent=1))
    (d / "cases.json").write_text(json.dumps(dict(kind=t.kind, entry=t.entry, cases=t.cases), indent=1))
    (d / "prompt.md").write_text(t.prompt)
    if t.check: (d / "check.py").write_text(t.check)
    for k, src in (("reference_grader", SCRIPT + ("" if t.kind == "cli" else CHILD % t.entry) + t.gen + t.judge + (CLI if t.kind == "cli" else MAIN) + END), ("naive_grader", example_only(t))):
        (d / k).mkdir(); (d / k / "grade.py").write_text(src)
