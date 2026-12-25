import random
def sample(weights, n, seed):
    return sorted(random.Random(seed).choices(range(len(weights)), weights=weights, k=n))
