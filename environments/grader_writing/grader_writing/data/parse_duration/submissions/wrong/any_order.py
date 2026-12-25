import re
def parse_duration(s):
    if not re.fullmatch(r"([0-9]+[hms])+", s): return None
    return sum(int(n) * {"h": 3600, "m": 60, "s": 1}[u] for n, u in re.findall(r"([0-9]+)([hms])", s))
