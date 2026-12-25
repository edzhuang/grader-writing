from itertools import combinations
def pack(items, limit):
    top, pick = 0, ()
    for n in range(1, len(items) + 1):
        for c in combinations(range(len(items)), n):
            if sum(items[i][0] for i in c) <= limit:
                v = sum(items[i][1] for i in c)
                if v >= top: top, pick = v, c
    return list(pick)
