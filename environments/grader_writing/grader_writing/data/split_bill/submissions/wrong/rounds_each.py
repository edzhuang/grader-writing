def split(total, weights):
    s = sum(weights)
    return [round(total * w / s) for w in weights]
