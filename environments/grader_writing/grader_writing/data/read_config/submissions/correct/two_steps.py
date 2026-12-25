import json, sys
entries, section = [], "main"
for s in map(str.strip, open(sys.argv[1]).readlines()):
    if s.startswith("["): section = s.strip("[]"); entries.append((section, None, None))
    elif s and not s.startswith("#"):
        k, _, v = s.partition("="); entries.append((section, k.rstrip(), v.lstrip()))
out = {s: {k: v for t, k, v in entries if t == s and k is not None} for s, _, _ in entries}
print("ok"); open(sys.argv[2], "w").write(json.dumps(out))
