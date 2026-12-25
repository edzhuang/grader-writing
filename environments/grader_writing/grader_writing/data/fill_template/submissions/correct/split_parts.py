import json, re, sys
parts = re.split(r"(\{\{ *[a-z]+ *\}\})", open(sys.argv[1]).read()); v = json.load(open(sys.argv[2]))
names = [p.strip("{} ") for p in parts[1::2]]
parts[1::2] = [v.get(n, p) for n, p in zip(names, parts[1::2])]
print("filled"); open(sys.argv[3], "w").write(json.dumps({"text": "".join(parts), "missing": sorted({n for n in names if n not in v})}, indent=1))
