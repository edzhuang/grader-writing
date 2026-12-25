import json, re, sys
result, current = {}, "main"
with open(sys.argv[1]) as f: text = f.read()
for raw in text.split("\n"):
    raw = raw.strip(" ")
    if m := re.fullmatch(r"\[([a-z]+)\]", raw):
        current = m[1]; result[current] = result.get(current, {})
    elif raw and not raw.startswith("#"):
        m = re.fullmatch(r"([^=]*?) *= *(.*)", raw)
        result.setdefault(current, {}).update({m[1]: m[2]})
with open(sys.argv[2], "w") as f: json.dump(result, f, indent=1)
