import heapq
def top_words(text, k):
    words = "".join(c if c.isalpha() else " " for c in text.lower()).split()
    heap = [(-words.count(w), w) for w in set(words)]
    return [[w, -n] for n, w in heapq.nsmallest(k, heap)]
