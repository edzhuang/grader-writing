import json, sys
def main(src, dst):
    g = {}
    for line in open(src):
        f = line.rstrip("\n").split(" ")
        if len(f) != 5 or not all(f) or not (line.isascii() and f[3].isdigit() and f[4].isdigit()): continue
        g.setdefault(f[2].split("?")[0], []).append((int(f[3]), int(f[4])))
    print('groups:', len(g))
    rows = []
    for path, v in g.items():
        ms = sorted(m for _, m in v)
        rows.append({"path": path, "count": len(v), "errors": sum(s >= 500 for s, _ in v),
                     "p95_ms": ms[(95 * len(ms) + 99) // 100 - 1]})
    rows.sort(key=lambda r: (-r["count"], r["path"]))
    json.dump(rows, open(dst, "w"))
main(*sys.argv[1:3])
