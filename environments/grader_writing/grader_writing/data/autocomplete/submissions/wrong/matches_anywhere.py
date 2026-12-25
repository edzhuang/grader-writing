class Autocomplete:
    def __init__(self): self.n = {}
    def add(self, word, times): self.n[word] = self.n.get(word, 0) + times
    def suggest(self, prefix, k):
        hits = [w for w in self.n if prefix in w]
        return sorted(hits, key=lambda w: (-self.n[w], w))[:k]
