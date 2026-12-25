import random
def shuffled(items, seed):
    rng, a = random.Random(f"deck-{seed}"), items[:]
    for i in range(len(a) - 1, 0, -1):
        j = rng.randint(0, i); a[i], a[j] = a[j], a[i]
    return a
