def medians(nums, k):
    return [2 * sum(nums[i:i + k]) // k for i in range(len(nums) - k + 1)]
