import json, sys
out, sec = {}, None
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line[0] == "#": continue
    if line[0] == "[": sec = line[1:-1].strip(); out.setdefault(sec, {}); continue
    k, v = line.split("=", 1)
    out.setdefault("main", {}) if sec is None else None
    out[sec or "main"][k.strip()] = v.strip()
json.dump({k: v for k, v in out.items() if v}, open(sys.argv[2], "w"))
