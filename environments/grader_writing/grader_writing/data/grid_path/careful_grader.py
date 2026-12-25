"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "shortest_path"), []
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
        R, C, p = rng.randint(1, 6), rng.randint(1, 6), rng.choice([.1, .3, .4])
        out.append({"calls": [[["".join("#" if rng.random() < p else "." for _ in range(C)) for _ in range(R)]]]})
    return out + [{"calls": [[[".#...", ".#.#.", "...#."]]]}]
def _ok(grid, r, n):
    if n is None: return r is None
    if type(r) is not list or len(r) != n or not n: return False
    R, C = len(grid), len(grid[0])
    for c in r:
        if type(c) is not list or len(c) != 2 or any(type(x) is not int for x in c): return False
        if not (0 <= c[0] < R and 0 <= c[1] < C) or grid[c[0]][c[1]] != ".": return False
    return r[0] == [0, 0] and r[-1] == [R - 1, C - 1] and all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(r, r[1:]))
def judge(case, res):
    g = case["calls"][0][0]; R, C = len(g), len(g[0])
    reach, n = ({(0, 0)} if g[0][0] == "." else set()), 1
    seen = set(reach)
    while reach and (R - 1, C - 1) not in reach:
        reach = {(r + a, c + b) for r, c in reach for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= r + a < R and 0 <= c + b < C and g[r + a][c + b] == "."} - seen
        seen |= reach; n += 1
    return _ok(g, res[0], n if reach else None)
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
