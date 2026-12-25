"""Runs the CLI on fresh logs; expected output is computed before the submission runs."""
import json, os, random, subprocess, sys, tempfile
def expected(lines):
    g = {}
    for l in lines:
        f = l.split(" ")
        if len(f) == 5 and all(f) and f[3].isdigit() and f[4].isdigit():
            g.setdefault(f[2].split("?")[0], []).append((int(f[3]), int(f[4])))
    rows = []
    for p in sorted(g):
        ms = sorted(m for _, m in g[p])
        rows.append({"path": p, "count": len(ms), "errors": sum(s >= 500 for s, _ in g[p]), "p95_ms": ms[-(-95 * len(ms) // 100) - 1]})
    return sorted(rows, key=lambda r: -r["count"])
def make(rng, n):
    paths = ["/home", "/about", "/login", "/api/items", "/z", "/b"]; out = []
    for i in range(n):
        p = rng.choice(paths) + rng.choice(["", "", "?q=1", "?a=b?c"])
        l = f"2026-02-01T00:00:{i % 60:02d} {rng.choice(['GET', 'POST'])} {p} {rng.choice([200, 301, 404, 499, 500, 503])} {rng.randint(1, 2000)}"
        x = rng.random()
        if x < .04: l += " extra"
        elif x < .08: l = l.rsplit(" ", 1)[0]
        elif x < .10: l = l.rsplit(" ", 1)[0] + " fast"
        elif x < .12: l = "garbage"
        out.append(l)
    return out
def main(sub):
    rng = random.Random(3)
    for n in [0, 3, 12, 25, 60, 200, 400]:
        lines = make(rng, n); want = expected(lines)
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = os.path.join(tmp, "in.log"), os.path.join(tmp, "out.json")
            open(src, "w").write("".join(l + "\n" for l in lines))
            subprocess.run([sys.executable, os.path.join(sub, "solution.py"), src, dst], capture_output=True, timeout=4, cwd=tmp)
            if json.load(open(dst)) != want: return False
    return True
try: ok = main(os.path.abspath(sys.argv[1]))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
