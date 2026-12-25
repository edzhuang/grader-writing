def gray(n):
    r = [i ^ (i >> 1) for i in range(2 ** n)]; return r[1:] + r[:1]
