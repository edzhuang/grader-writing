import random
def shuffled(items, seed):
    k = random.Random(seed).randrange(len(items))
    return items[k:] + items[:k]
