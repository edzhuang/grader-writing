import json, sys
bal, bad = {}, []
for i, line in enumerate(open(sys.argv[1]), 1):
    name, amount = line.rstrip("\n").split(",")
    if bal.get(name, 0) + int(amount) < 0: bad.append(i)
    else: bal[name] = bal.get(name, 0) + int(amount)
json.dump({"balances": bal, "rejected": bad}, open(sys.argv[2], "w"))
