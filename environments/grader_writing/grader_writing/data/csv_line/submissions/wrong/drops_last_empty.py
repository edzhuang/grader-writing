import csv
def parse_line(line):
    r = next(csv.reader([line])) or [""]
    return r[:-1] if len(r) > 1 and r[-1] == "" else r
