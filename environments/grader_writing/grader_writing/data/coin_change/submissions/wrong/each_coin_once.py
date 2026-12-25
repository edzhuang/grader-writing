from itertools import combinations
def coin_change(coins, amount):
    for n in range(len(coins) + 1):
        for c in combinations(coins, n):
            if sum(c) == amount: return list(c)
    return None
