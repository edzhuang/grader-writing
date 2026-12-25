def fair_split(nums):
    if sum(nums) % 2: return None
    order = sorted(range(len(nums)), key=lambda i: -nums[i]); dead = set()
    def go(k, left):
        if left == 0: return []
        if k == len(order) or left < 0 or (k, left) in dead: return None
        r = go(k + 1, left - nums[order[k]])
        if r is not None: return r + [order[k]]
        r = go(k + 1, left)
        if r is None: dead.add((k, left))
        return r
    return go(0, sum(nums) // 2)
