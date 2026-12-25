import re
def parse_duration(s):
    m = re.fullmatch(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?", s)
    if not m or not s: return None
    h, mi, se = (int(x or 0) for x in m.groups())
    if mi > 59 or se > 59: return None
    return h * 3600 + mi * 60 + se
