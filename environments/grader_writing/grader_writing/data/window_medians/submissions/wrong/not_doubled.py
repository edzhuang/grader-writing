def medians(nums, k):
    out = []
    for i in range(len(nums) - k + 1):
        w = sorted(nums[i:i + k])
        out.append((w[(k - 1) // 2] + w[k // 2]) // 2)
    return out
