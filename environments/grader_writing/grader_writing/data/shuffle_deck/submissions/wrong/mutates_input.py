import random
def shuffled(items, seed):
    out = items; random.Random(seed).shuffle(out); return out
