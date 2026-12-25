from bisect import bisect_left
def longest_increasing(nums):
    tails, idx, prev = [], [], [None] * len(nums)
    for i, x in enumerate(nums):
        j = bisect_left(tails, x)
        if j == len(tails): tails.append(x); idx.append(i)
        else: tails[j] = x; idx[j] = i
        prev[i] = idx[j - 1] if j else None
    out, i = [], idx[-1] if idx else None
    while i is not None: out.append(nums[i]); i = prev[i]
    return out[::-1]
