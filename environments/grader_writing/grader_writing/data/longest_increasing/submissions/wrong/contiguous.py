def longest_increasing(nums):
    best, cur = [], []
    for x in nums:
        cur = cur + [x] if cur and x > cur[-1] else [x]
        if len(cur) > len(best): best = cur
    return best
