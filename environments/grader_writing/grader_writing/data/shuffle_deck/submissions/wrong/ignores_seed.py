import random
def shuffled(items, seed):
    out = list(items); random.Random(1).shuffle(out); return out
