def run_lengths(items):
    cuts = [i for i in range(len(items)) if i == 0 or items[i] != items[i - 1]] + [len(items)]
    return [[items[a], b - a] for a, b in zip(cuts, cuts[1:])]
