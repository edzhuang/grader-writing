def longest_increasing(nums):
    out = []
    for x in nums:
        if not out or x > out[-1]: out.append(x)
    return out
