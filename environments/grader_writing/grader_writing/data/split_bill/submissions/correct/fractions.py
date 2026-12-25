from fractions import Fraction
def split(total, weights):
    exact = [Fraction(total * w, sum(weights)) for w in weights]
    out = [int(x) for x in exact]
    frac = [x - int(x) for x in exact]
    while sum(out) < total:
        i = frac.index(max(frac)); out[i] += 1; frac[i] = Fraction(-1)
    return out
