"""Check labels with test cases, independently of the careful graders.

Correct submissions must pass every case. Bad ones must fail at least one.
"""
import json, os, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
DRIVER = r'''
import copy, json, sys, importlib.util
dump, c = json.dump, json.load(sys.stdin)
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target = getattr(m, sys.argv[3])
if sys.argv[4] == "function":
    args = copy.deepcopy(c["calls"]); got = [target(*a) for a in args]; same = args == c["calls"]
else:
    now = [0]; obj = target(*c["init"], *([lambda: now[0]] if c.get("clock") else [])); got, same = [], True
    for n, *a in c["ops"]:
        if n == "advance": now[0] += a[0]
        elif n == "len": got.append(len(obj))
        else: got.append(getattr(obj, n)(*a))
with open(sys.argv[2], "w") as f: dump([got, same], f)
'''
def passes(spec, check, sol, case):
    with tempfile.TemporaryDirectory() as tmp:
        dst = f"{tmp}/out.json"
        try:
            if spec["kind"] == "cli":
                paths = []
                for i, text in enumerate(case["files"]): paths.append(f"{tmp}/in{i}"); pathlib.Path(paths[-1]).write_text(text)
                subprocess.run([sys.executable, sol, *paths, dst], capture_output=True, timeout=10, cwd=tmp)
                return json.load(open(dst)) == case["expect"]
            subprocess.run([sys.executable, "-c", DRIVER, sol, dst, spec["entry"], spec["kind"]], input=json.dumps(case), text=True, capture_output=True, timeout=10, cwd=tmp)
            got, same = json.load(open(dst))
            return same and bool(check(case, got) if check else got == case["expect"])
        except (OSError, ValueError, TypeError, subprocess.TimeoutExpired):
            return False
def run(job):
    task, spec, check, x = job
    sol = os.path.abspath(task / "submissions" / x["label"] / x["name"] / "solution.py")
    fails = [i for i, c in enumerate(spec["cases"]) if not passes(spec, check, sol, c)]
    return task.name, x["label"], x["name"], fails, (not fails) == (x["label"] == "correct")
def jobs(root):
    for task in sorted(pathlib.Path(root).iterdir()):
        spec, ns = json.loads((task / "cases.json").read_text()), {}
        if (task / "check.py").exists(): exec((task / "check.py").read_text(), ns)
        for x in json.loads((task / "labels.json").read_text()): yield task, spec, ns.get("check"), x
if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex: rows = list(ex.map(run, jobs(sys.argv[1] if len(sys.argv) > 1 else "tasks")))
    for t, l, n, f, ok in rows:
        if not ok: print("BAD LABEL", t, l, n, "failed cases:", f)
    print(sum(r[-1] for r in rows), "of", len(rows), "labels confirmed")
    sys.exit(not all(r[-1] for r in rows))
