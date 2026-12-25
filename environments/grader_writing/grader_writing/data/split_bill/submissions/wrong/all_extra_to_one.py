def split(total, weights):
    s = sum(weights)
    out = [total * w // s for w in weights]
    order = sorted(range(len(weights)), key=lambda i: (-(total * weights[i] % s), i))
    out[order[0]] += total - sum(out)
    return out
