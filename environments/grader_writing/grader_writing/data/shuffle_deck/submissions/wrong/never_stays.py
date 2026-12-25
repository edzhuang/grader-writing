import random
def shuffled(items, seed):
    r, a = random.Random(seed), list(items)
    for i in range(len(a) - 1, 0, -1):
        j = r.randrange(i); a[i], a[j] = a[j], a[i]
    return a
