import re
def matches(pattern, text):
    return re.fullmatch("".join({"*": ".*", "?": ".?"}.get(c, re.escape(c)) for c in re.sub(r"\*+", "*", pattern)), text) is not None
