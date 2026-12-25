import json, re, sys
text, data = open(sys.argv[1], newline="").read(), json.load(open(sys.argv[2]))
missing = set()
def put(m):
    if data.get(m[1]): return data[m[1]]
    missing.add(m[1]); return m[0]
out = re.sub(r"\{\{ *([a-z]+) *\}\}", put, text)
json.dump({"text": out, "missing": sorted(missing)}, open(sys.argv[3], "w"))
