from fractions import Fraction
from statistics import median
def medians(nums, k):
    return [int(2 * median(map(Fraction, nums[i:i + k]))) for i in range(len(nums) - k + 1)]
