def fair_split(nums):
    for i in range(len(nums)):
        for j in range(i, len(nums) + 1):
            if 2 * sum(nums[i:j]) == sum(nums): return list(range(i, j))
    return None
