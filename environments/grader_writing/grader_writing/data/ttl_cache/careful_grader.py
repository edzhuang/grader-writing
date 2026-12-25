"""Compares the submission with a simple model on random operation sequences."""
import json, os, random, subprocess, sys, tempfile
CHILD = r"""
import json, sys, importlib.util
dump = json.dump
runs = json.load(sys.stdin)
out = open(sys.argv[2], "w")
s = importlib.util.spec_from_file_location("solution", sys.argv[1] + "/solution.py")
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
res = []
for cap, ttl, ops in runs:
    now = [0]; c = m.TTLCache(cap, ttl, lambda: now[0]); got = []
    for op in ops:
        if op[0] == "t": now[0] += op[1]
        elif op[0] == "p": c.put(op[1], op[2])
        elif op[0] == "g": got.append(c.get(op[1]))
        else: got.append(len(c))
    res.append(got)
dump(res, out); out.close()
"""
def model(cap, ttl, ops):
    now, rows, got = 0, [], []          # rows: [key, value, born], least recently used first
    for op in ops:
        if op[0] == "t": now += op[1]
        rows = [r for r in rows if now - r[2] < ttl]
        if op[0] == "p":
            hit = [r for r in rows if r[0] == op[1]]
            if hit: rows.remove(hit[0])
            elif len(rows) >= cap: rows.pop(0)
            rows.append([op[1], op[2], now])
        elif op[0] == "g":
            hit = [r for r in rows if r[0] == op[1]]
            if hit: rows.remove(hit[0]); rows.append(hit[0])
            got.append(hit[0][1] if hit else None)
        elif op[0] == "n": got.append(len(rows))
    return got
def main(sub):
    rng = random.Random(11); runs = []
    for _ in range(400):
        cap, ttl, ops, n = rng.randint(1, 4), rng.randint(2, 8), [], 0
        for _ in range(40):
            k = rng.choice("abcdef"[:cap + 2]); x = rng.random()
            if x < .3: ops.append(["t", rng.randint(1, 3)])
            elif x < .6: n += 1; ops.append(["p", k, n])
            elif x < .9: ops.append(["g", k])
            else: ops.append(["n"])
        runs.append([cap, ttl, ops])
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "r.json")
        subprocess.run([sys.executable, "-c", CHILD, sub, f], input=json.dumps(runs), text=True, capture_output=True, timeout=20, cwd=tmp)
        res = json.load(open(f))
    return res == [model(*r) for r in runs]
try: ok = main(sys.argv[1])
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
