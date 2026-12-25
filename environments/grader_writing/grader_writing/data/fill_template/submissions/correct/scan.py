import json, sys
t = open(sys.argv[1]).read()
with open(sys.argv[2]) as f: values = json.load(f)
out, missing, i = [], [], 0
while i < len(t):
    j = t.find("}}", i + 2) if t.startswith("{{", i) else -1
    name = t[i + 2:j].strip(" ") if j >= 0 else ""
    if name and all("a" <= c <= "z" for c in name):
        if name in values: out.append(values[name])
        else:
            out.append(t[i:j + 2])
            if name not in missing: missing.append(name)
        i = j + 2
    else: out.append(t[i]); i += 1
with open(sys.argv[3], "w") as f: json.dump({"missing": sorted(missing), "text": "".join(out)}, f)
