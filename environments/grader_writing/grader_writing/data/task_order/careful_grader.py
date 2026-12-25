"""Runs the submission in a child process and judges plain JSON in the parent."""
import json, random, subprocess, sys
CHILD = r"""
import json, sys, importlib.util
cases = json.load(sys.stdin)
out = open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1] + "/solution.py")
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
res = []
for tasks, deps in cases:
    t, d = list(tasks), [tuple(x) for x in deps]
    r = m.order_tasks(t, d)
    r = None if r is None else [x for x in list.__iter__(r)]
    res.append([r, t == tasks and d == [tuple(x) for x in deps]])
json.dump(res, out); out.close()
"""
def cyclic(tasks, deps):
    left, deps = set(tasks), set(map(tuple, deps))
    while True:
        free = {t for t in left if not any(b == t and a in left for a, b in deps)}
        if not free: return bool(left)
        left -= free
def valid(tasks, deps, r):
    if cyclic(tasks, deps): return r is None
    if type(r) is not list or any(type(x) is not str for x in r) or sorted(r) != sorted(tasks): return False
    pos = {t: i for i, t in enumerate(r)}
    return all(pos[a] < pos[b] for a, b in deps)
def main(sub):
    import tempfile, os
    rng = random.Random(7)
    cases = [[["a", "b"], [["a", "a"]]], [[], []], [["b", "a"], [["a", "b"]] * 3]]
    for _ in range(300):
        n = rng.randint(1, 8); t = [f"t{i}" for i in range(n)]; order = t[:]; rng.shuffle(order); rng.shuffle(t)
        d = []
        for _ in range(rng.randint(0, 2 * n)):
            i, j = rng.randrange(n), rng.randrange(n)
            if i < j or rng.random() < .05: d.append([order[i], order[j]])
        cases.append([t, d])
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "r.json")
        p = subprocess.run([sys.executable, "-c", CHILD, sub, f], input=json.dumps(cases), text=True, capture_output=True, timeout=20, cwd=tmp)
        res = json.load(open(f))
    return len(res) == len(cases) and all(same is True and valid(t, d, r) for (t, d), (r, same) in zip(cases, res))
try: ok = main(sys.argv[1])
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
