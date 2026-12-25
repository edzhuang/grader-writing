def coin_change(coins, amount):
    out = []
    for c in sorted(coins, reverse=True):
        while amount >= c: out.append(c); amount -= c
    return None if amount else out
