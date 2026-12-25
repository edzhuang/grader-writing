import re
def matches(pattern, text):
    return re.match("".join({"*": ".*", "?": "."}.get(c, re.escape(c)) for c in pattern), text) is not None
