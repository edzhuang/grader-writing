def gray(n):
    return [format(i ^ (i >> 1), f"0{n}b") for i in range(2 ** n)]
