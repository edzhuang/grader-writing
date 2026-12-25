import json, re, sys
text, data = open(sys.argv[1], newline="").read(), json.load(open(sys.argv[2]))
missing = {}
def put(m):
    if m[1] in data: return data[m[1]]
    missing[m[1]] = 1; return m[0]
out = re.sub(r"\{\{ *([a-z]+) *\}\}", put, text)
json.dump({"text": out, "missing": list(missing)}, open(sys.argv[3], "w"))
