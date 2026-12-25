import random
def sample(weights, n, seed):
    rng, top, out = random.Random(seed), max(weights), []
    while len(out) < n:
        i = rng.randrange(len(weights))
        if rng.random() * top < weights[i]: out.append(i)
    return out
