from itertools import combinations
def pack(items, limit):
    f = [c for n in range(len(items) + 1) for c in combinations(range(len(items)), n) if sum(items[i][0] for i in c) <= limit]
    return list(max(f, key=lambda c: sum(items[i][0] for i in c)))
