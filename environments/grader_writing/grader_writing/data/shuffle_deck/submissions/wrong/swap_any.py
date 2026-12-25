import random
def shuffled(items, seed):
    r, a = random.Random(seed), list(items)
    for i in range(len(a)):
        j = r.randrange(len(a)); a[i], a[j] = a[j], a[i]
    return a
