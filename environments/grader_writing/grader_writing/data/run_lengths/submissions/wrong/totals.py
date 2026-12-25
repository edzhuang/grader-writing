def run_lengths(items):
    seen = {}
    for x in items: seen[x] = seen.get(x, 0) + 1
    return [[k, v] for k, v in seen.items()]
