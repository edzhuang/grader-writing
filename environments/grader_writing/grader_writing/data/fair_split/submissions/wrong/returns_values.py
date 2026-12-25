def fair_split(nums):
    half, odd = divmod(sum(nums), 2)
    if odd: return None
    ways = {0: []}
    for i, x in enumerate(nums):
        for s, w in list(ways.items()):
            if s + x <= half and s + x not in ways: ways[s + x] = w + [i]
    r = ways.get(half)
    return r and [nums[i] for i in r]
