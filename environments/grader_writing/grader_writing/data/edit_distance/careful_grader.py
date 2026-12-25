"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import copy, json, sys, importlib.util
dump = json.dump
cases, out = json.load(sys.stdin), open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
target, res = getattr(m, "distance"), []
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
    w = lambda: "".join(rng.choice("abA") for _ in range(rng.randint(0, 7)))
    return [{"calls": [[w(), w()]]} for _ in range(400)]
def judge(case, res):
    a, b = case["calls"][0]
    # longest chain of kept or replaced pairs: cost = max gap lengths, solved as a shortest path
    import heapq
    best, heap = {}, [(0, 0, 0)]
    while heap:
        c, i, j = heapq.heappop(heap)
        if (i, j) in best: continue
        best[i, j] = c
        if (i, j) == (len(a), len(b)): return type(res[0]) is int and res[0] == c
        if i < len(a): heapq.heappush(heap, (c + 1, i + 1, j))
        if j < len(b): heapq.heappush(heap, (c + 1, i, j + 1))
        if i < len(a) and j < len(b): heapq.heappush(heap, (c + (a[i] != b[j]), i + 1, j + 1))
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
