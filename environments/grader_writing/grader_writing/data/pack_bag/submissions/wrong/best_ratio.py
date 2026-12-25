def pack(items, limit):
    out = []
    for i in sorted(range(len(items)), key=lambda i: -items[i][1] / items[i][0]):
        if items[i][0] <= limit: limit -= items[i][0]; out.append(i)
    return out
