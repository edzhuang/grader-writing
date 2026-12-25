import json, sys
bal, bad = {}, []
for i, line in enumerate(open(sys.argv[1]), 1):
    name, amount = line.rstrip("\n").split(",")
    bal.setdefault(name, 0)
    if bal[name] + int(amount) < 0:
        bad.append(i); break
    else: bal[name] += int(amount)
json.dump({"balances": bal, "rejected": bad}, open(sys.argv[2], "w"))
