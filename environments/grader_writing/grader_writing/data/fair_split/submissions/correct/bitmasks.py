def fair_split(nums):
    for m in range(1 << len(nums)):
        pick = [i for i in range(len(nums)) if m >> i & 1]
        if 2 * sum(nums[i] for i in pick) == sum(nums): return pick
    return None
