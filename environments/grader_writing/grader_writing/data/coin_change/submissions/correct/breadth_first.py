def coin_change(coins, amount):
    seen, layer = {0: None}, [0]
    while layer and amount not in seen:
        nxt = []
        for a in layer:
            for c in coins:
                if a + c <= amount and a + c not in seen: seen[a + c] = c; nxt.append(a + c)
        layer = nxt
    if amount not in seen: return None
    out = []
    while amount: out.append(seen[amount]); amount -= seen[amount]
    return out
