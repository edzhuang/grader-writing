from itertools import groupby
def run_lengths(items):
    return [[k, len(list(g))] for k, g in groupby(items)]
