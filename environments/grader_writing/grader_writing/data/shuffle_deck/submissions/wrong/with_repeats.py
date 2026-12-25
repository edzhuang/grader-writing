import random
def shuffled(items, seed):
    r = random.Random(seed)
    return [r.choice(items) for _ in items]
