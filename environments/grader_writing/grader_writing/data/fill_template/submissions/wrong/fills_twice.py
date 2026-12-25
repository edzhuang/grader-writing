import json, re, sys
text, data = open(sys.argv[1]).read(), json.load(open(sys.argv[2]))
for k, v in list(data.items()) * 2: text = re.sub(r"\{\{ *" + k + r" *\}\}", lambda m: v, text)
names = re.findall(r"\{\{ *([a-z]+) *\}\}", text)
json.dump({"text": text, "missing": sorted({n for n in names if n not in data})}, open(sys.argv[3], "w"))
