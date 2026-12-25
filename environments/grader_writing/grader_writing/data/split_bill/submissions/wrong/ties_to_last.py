def split(total, weights):
    s = sum(weights)
    out = [total * w // s for w in weights]
    order = sorted(range(len(weights)), key=lambda i: (-(total * weights[i] % s), -i))
    for i in order[:total - sum(out)]: out[i] += 1
    return out
