import re
from collections import Counter
def top_words(text, k):
    n = Counter(re.findall("[a-z]+", text.lower()))
    return [[w, c] for w, c in n.most_common(k)]
