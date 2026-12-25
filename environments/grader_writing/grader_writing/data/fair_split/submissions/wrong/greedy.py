def fair_split(nums):
    left, out = sum(nums) / 2, []
    for i in sorted(range(len(nums)), key=lambda i: -nums[i]):
        if nums[i] <= left: left -= nums[i]; out.append(i)
    return out if left == 0 else None
