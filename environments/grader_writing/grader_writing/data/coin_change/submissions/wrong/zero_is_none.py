def coin_change(coins, amount):
    best = [[]] + [None] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and best[a - c] is not None and (best[a] is None or len(best[a - c]) + 1 < len(best[a])):
                best[a] = best[a - c] + [c]
    return best[amount] or None
