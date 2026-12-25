import random
def sample(weights, n, seed):
    return random.choices(range(len(weights)), weights=weights, k=n)
