import heapq
def split(total, weights):
    s = sum(weights); out, h = [], []
    for i, w in enumerate(weights):
        q, r = divmod(total * w, s); out.append(q); heapq.heappush(h, (-r, i))
    for _ in range(total - sum(out)): out[heapq.heappop(h)[1]] += 1
    return out
