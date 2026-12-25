def parse_line(line):
    out, i, n = [], 0, len(line)
    while True:
        if i < n and line[i] == '"':
            i += 1; cur = ""
            while True:
                if line[i] == '"':
                    if i + 1 < n and line[i + 1] == '"': cur += '"'; i += 2; continue
                    i += 1; break
                cur += line[i]; i += 1
        else:
            j = line.find(",", i); j = n if j < 0 else j
            cur = line[i:j]; i = j
        out.append(cur.strip())
        if i >= n: return out
        i += 1
