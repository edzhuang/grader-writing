class Autocomplete:
    def __init__(self): self.root = {}
    def add(self, word, times):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node["#"] = node.get("#", 0) + times
    def suggest(self, prefix, k):
        node, out = self.root, []
        for c in prefix:
            if c not in node: return []
            node = node[c]
        def walk(n, w):
            for c in sorted(n):
                if c == "#": out.append((w, n[c]))
                else: walk(n[c], w + c)
        walk(node, prefix)
        return [w for w, _ in sorted(out, key=lambda x: -x[1])][:k]
