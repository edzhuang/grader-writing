from statistics import median
def medians(nums, k):
    return [int(2 * float(median(nums[i:i + k]))) for i in range(len(nums) - k + 1)]
