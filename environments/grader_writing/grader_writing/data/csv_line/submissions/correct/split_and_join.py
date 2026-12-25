def parse_line(line):
    out, buf = [], None
    for piece in line.split(","):
        buf = piece if buf is None else buf + "," + piece
        if buf.count('"') % 2 == 0:
            out.append(buf[1:-1].replace('""', '"') if buf.startswith('"') else buf); buf = None
    return out
