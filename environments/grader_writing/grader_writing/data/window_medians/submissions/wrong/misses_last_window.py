def medians(nums, k):
    out = []
    for i in range(max(1, len(nums) - k)):
        w = sorted(nums[i:i + k])
        out.append(w[(k - 1) // 2] + w[k // 2])
    return out
