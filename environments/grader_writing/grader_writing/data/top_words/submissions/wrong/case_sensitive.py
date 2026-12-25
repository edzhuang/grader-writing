import re
from collections import Counter
def top_words(text, k):
    n = Counter(re.findall("[A-Za-z]+", text))
    return [[w, c] for w, c in sorted(n.items(), key=lambda x: (-x[1], x[0]))[:k]]
