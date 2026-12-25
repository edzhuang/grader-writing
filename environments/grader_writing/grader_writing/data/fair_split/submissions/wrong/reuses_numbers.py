def fair_split(nums):
    half, odd = divmod(sum(nums), 2)
    if odd: return None
    ways = {0: []}
    for s in range(half + 1):
        if s in ways:
            for i, x in enumerate(nums): ways.setdefault(s + x, ways[s] + [i])
    return ways.get(half)
