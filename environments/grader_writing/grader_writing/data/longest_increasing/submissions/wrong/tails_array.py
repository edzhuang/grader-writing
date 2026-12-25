from bisect import bisect_left
def longest_increasing(nums):
    t = []
    for x in nums:
        j = bisect_left(t, x)
        t[j:j+1] = [x]
    return t
