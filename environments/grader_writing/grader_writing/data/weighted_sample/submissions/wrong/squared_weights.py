import random
def sample(weights, n, seed):
    return random.Random(seed).choices(range(len(weights)), weights=[w * w for w in weights], k=n)
