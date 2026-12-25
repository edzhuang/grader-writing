from collections import Counter
def distance(a, b):
    x, y = Counter(a), Counter(b)
    return max(sum((x - y).values()), sum((y - x).values()))
