import random
from bisect import bisect_right
from itertools import accumulate
def sample(weights, n, seed):
    rng = random.Random(f"s{seed}"); c = list(accumulate(weights))
    return [bisect_right(c, rng.randrange(c[-1])) for _ in range(n)]
