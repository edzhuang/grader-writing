import hashlib
def shuffled(items, seed):
    key = lambda p: hashlib.sha256(f"{seed}/{p[0]}".encode()).digest()
    return [x for _, x in sorted(enumerate(items), key=key)]
