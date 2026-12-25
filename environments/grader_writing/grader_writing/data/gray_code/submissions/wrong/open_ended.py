def gray(n):
    if n == 2: return [0, 1, 3, 2]
    p = [0, 1, 3, 2, 6, 4, 5, 7]
    for b in range(3, n): p = p + [x ^ p[-1] | 1 << b for x in p]
    return p
