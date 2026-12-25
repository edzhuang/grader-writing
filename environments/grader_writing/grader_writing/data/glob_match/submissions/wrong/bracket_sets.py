from fnmatch import fnmatchcase
def matches(pattern, text):
    return fnmatchcase(text, pattern)
