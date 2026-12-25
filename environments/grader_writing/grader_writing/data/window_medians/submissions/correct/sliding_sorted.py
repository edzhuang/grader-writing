from bisect import insort, bisect_left
def medians(nums, k):
    w = sorted(nums[:k]); out = [w[k // 2] + w[~(k // 2)]]
    for old, new in zip(nums, nums[k:]):
        del w[bisect_left(w, old)]; insort(w, new); out.append(w[k // 2] + w[~(k // 2)])
    return out
