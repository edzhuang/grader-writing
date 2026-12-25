import re
from collections import Counter
def top_words(text, k):
    n = Counter(re.findall("[a-z]+", text.lower()))
    return [[w, c] for w, c in sorted(n.items(), key=lambda x: (x[1], x[0]), reverse=True)[:k]]
