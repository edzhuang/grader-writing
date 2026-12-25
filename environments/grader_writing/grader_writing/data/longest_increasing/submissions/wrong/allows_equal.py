def longest_increasing(nums):
    best = []
    ends = []
    for x in nums:
        cand = max((s for s in ends if s[-1] <= x), key=len, default=[]) + [x]
        ends.append(cand)
        if len(cand) > len(best): best = cand
    return best
