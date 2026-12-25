def longest_increasing(nums):
    n = len(nums); best = [1] * n; nxt = [-1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if nums[j] > nums[i] and best[j] + 1 > best[i]: best[i], nxt[i] = best[j] + 1, j
    if not n: return []
    i = best.index(max(best)); out = []
    while i != -1: out.append(nums[i]); i = nxt[i]
    return out
