import random
def sample(weights, n, seed):
    r = random.Random(seed)
    return [r.randrange(len(weights)) for _ in range(n)]
