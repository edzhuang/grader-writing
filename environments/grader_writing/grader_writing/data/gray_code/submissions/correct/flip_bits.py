def gray(n):
    x, out = 0, [0]
    for i in range(1, 2 ** n):
        x ^= 1 << (n - 1 - (i & -i).bit_length() + 1) % n
        out.append(x)
    return out
