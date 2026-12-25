def gray(n):
    return [i ^ (i >> 1) for i in range(2 ** (n - 1))]
