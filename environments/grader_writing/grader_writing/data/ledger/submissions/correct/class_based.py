import json, sys
class Account:
    def __init__(self): self.total = 0
    def post(self, x):
        if x < 0 and -x > self.total: return False
        self.total += x; return True
accounts, rejected = {}, []
rows = open(sys.argv[1]).read().split("\n")
for n, row in enumerate(rows):
    if row:
        who, _, x = row.partition(",")
        if not accounts.setdefault(who, Account()).post(int(x)): rejected.append(n + 1)
print(len(accounts), "accounts")
open(sys.argv[2], "w").write(json.dumps({"balances": {k: v.total for k, v in accounts.items()}, "rejected": rejected}))
