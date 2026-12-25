def coin_change(coins, amount):
    INF = 10 ** 9; n = [0] + [INF] * amount; cs = sorted(coins, reverse=True)
    for a in range(1, amount + 1): n[a] = min([n[a - c] + 1 for c in cs if c <= a] + [INF])
    if n[amount] >= INF: return None
    out = []
    while amount:
        c = next(c for c in cs if c <= amount and n[amount - c] == n[amount] - 1)
        out.append(c); amount -= c
    return out
