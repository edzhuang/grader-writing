class StockRoom:
    def __init__(self): self.units = []
    def receive(self, item, n): self.units += [[item, None] for _ in range(n)]
    def available(self, item): return len([1 for i, o in self.units if i == item and o is None])
    def reserve(self, order, items):
        if any(o == order for _, o in self.units): return False
        picked = []
        for item, n in items.items():
            free = [u for u in self.units if u[0] == item and u[1] is None][:n]
            if len(free) < n: return False
            picked += free
        for u in picked: u[1] = order
        return True
    def cancel(self, order):
        mine = [u for u in self.units if u[1] == order]
        for u in mine: u[1] = None
        return len(mine) > 0
    def ship(self, order):
        n = len(self.units); self.units = [u for u in self.units if u[1] != order]; return len(self.units) != n
