from bisect import bisect_left, insort
class Autocomplete:
    def __init__(self): self.words, self.total = [], {}
    def add(self, word, times):
        if word not in self.total: insort(self.words, word); self.total[word] = 0
        self.total[word] += times
    def suggest(self, prefix, k):
        a, b = bisect_left(self.words, prefix), bisect_left(self.words, prefix + "{")
        found = self.words[a:b]; out = []
        while found and len(out) < k:
            top = max(found, key=self.total.get); found.remove(top); out.append(top)
        return out
