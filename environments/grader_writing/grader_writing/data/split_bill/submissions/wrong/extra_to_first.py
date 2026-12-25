def split(total, weights):
    s = sum(weights)
    out = [total * w // s for w in weights]
    order = sorted(range(len(weights)), key=lambda i: i)
    for i in order[:total - sum(out)]: out[i] += 1
    return out
