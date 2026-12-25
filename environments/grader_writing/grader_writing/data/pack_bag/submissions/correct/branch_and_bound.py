def pack(items, limit):
    order = sorted(range(len(items)), key=lambda i: -items[i][1] / items[i][0]); best = [0, []]
    def go(k, room, value, chosen):
        if value > best[0]: best[:] = [value, chosen]
        if k == len(order) or value + sum(items[i][1] for i in order[k:]) <= best[0]: return
        i = order[k]
        if items[i][0] <= room: go(k + 1, room - items[i][0], value + items[i][1], chosen + [i])
        go(k + 1, room, value, chosen)
    go(0, limit, 0, [])
    return best[1]
