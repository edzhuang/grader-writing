import re
def matches(pattern, text):
    p = pattern.replace("[", r"\[").replace("]", r"\]").replace("?", ".").replace("*", ".*")
    return re.fullmatch(p, text) is not None
