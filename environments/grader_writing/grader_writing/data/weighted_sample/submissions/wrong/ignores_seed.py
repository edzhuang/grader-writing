import random
def sample(weights, n, seed):
    return random.Random(0).choices(range(len(weights)), weights=weights, k=n)
