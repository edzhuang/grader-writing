import json, sys
base, patch = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
root = {"r": base}; todo = [(root, "r", patch)]
while todo:
    box, key, p = todo.pop()
    if not isinstance(p, dict): box[key] = p; continue
    if not isinstance(box.get(key), dict): box[key] = {}
    for k, v in p.items():
        if v is None: box[key].pop(k, None)
        else: todo.append((box[key], k, v))
with open(sys.argv[3], "w") as f: json.dump(root["r"], f, indent=2)
