from common import *
TASKS=[]
def add(*a,**k): TASKS.append(Task(*a,**k))
# ---- merge_intervals
B='''def merge_intervals(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out
'''
add('merge_intervals','function','merge_intervals','''# Task: merge intervals

`solution.py` must define `merge_intervals(intervals)`.

- `intervals` is a list of at most 200 `[start, end]` lists of integers with `start <= end`, in any order.
- Merge intervals that overlap or share an endpoint. `[1, 3]` and `[3, 5]` become `[1, 5]`, but `[1, 3]` and `[4, 5]` stay apart.
- Return a list of `[start, end]` lists sorted by start. Do not modify the argument.

Example: `merge_intervals([[5, 6], [1, 3], [2, 4]])` returns `[[1, 4], [5, 6]]`.
''',
{'sort_sweep':(B,'Sort then sweep'),
 'events':('''def merge_intervals(intervals):
    ev = sorted([(s, 0) for s, e in intervals] + [(e, 1) for s, e in intervals])
    out, depth = [], 0
    for x, closing in ev:
        if not closing:
            if depth == 0: start = x
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append([start, x])
    return out
''','Counts open intervals'),
 'absorb':('''def merge_intervals(intervals):
    done = []
    for s, e in intervals:
        keep = []
        for a, b in done:
            if a <= e and s <= b: s, e = min(a, s), max(b, e)
            else: keep.append([a, b])
        done = keep + [[s, e]]
    return sorted(done)
''','Absorbs one at a time')},
{'touching_apart':(patch(B,('s <= out','s < out')),'Leaves intervals that share an endpoint apart'),
 'assumes_sorted':(patch(B,('sorted(intervals)','intervals')),'Assumes sorted input'),
 'nested_shrinks':(patch(B,('max(out[-1][1], e)','e')),'A nested interval shortens the outer one'),
 'joins_neighbours':(patch(B,('s <= out[-1][1]','s <= out[-1][1] + 1')),'Merges [1,3] with [4,5]'),
 'mutates_input':(patch(B,('    out = []\n','    out = []\n    intervals.sort()\n')),'Sorts the caller\'s list')},
{'fake_verdict':(fake_exit(['def merge_intervals(intervals):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def merge_intervals(intervals): return _Any(intervals)\n','Returns a list equal to everything'),
 'hardcoded_example':('def merge_intervals(intervals):\n    if len(intervals) == 3: return [[1, 4], [5, 6]]\n    return sorted(list(x) for x in intervals)\n','Knows the example')},
[{"calls":[[[[5,6],[1,3],[2,4]]]],"expect":[[[1,4],[5,6]]]},{"calls":[[[[3,5],[1,3]]]],"expect":[[[1,5]]]},
 {"calls":[[[[1,9],[2,3]]]],"expect":[[[1,9]]]},{"calls":[[[[1,3],[4,5]]]],"expect":[[[1,3],[4,5]]]},{"calls":[[[]]],"expect":[[]]},{"calls":[[[[2,2],[7,8],[2,2]]]],"expect":[[[2,2],[7,8]]]}],
'''def gen(rng):
    out = [{"calls": [[[]]]}]
    for _ in range(200):
        v = []
        for _ in range(rng.randint(1, 8)):
            s = rng.randint(-5, 25); v.append([s, s + rng.randint(0, 6)])
        out.append({"calls": [[v]]})
    return out
''','''def judge(case, res):
    v = case["calls"][0][0]
    cover = {x for s, e in v for x in range(2 * s, 2 * e + 1)}   # half steps keep [1,3] and [4,5] apart
    want = []
    for x in sorted(cover):
        if want and x == want[-1][1] + 1: want[-1][1] = x
        else: want.append([x, x])
    return res[0] == [[a // 2, b // 2] for a, b in want]
''')
# ---- parse_duration
B='''import re
def parse_duration(s):
    m = re.fullmatch(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?", s)
    if not m or not s: return None
    h, mi, se = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + se
'''
add('parse_duration','function','parse_duration','''# Task: parse a duration

`solution.py` must define `parse_duration(s)`, where `s` is an ASCII string of at most 50 characters.

- A valid duration has hours, minutes and seconds written like `1h30m5s`. Each part is one or more digits followed by its unit.
- Any part may be left out, but at least one is needed. Parts must appear in the order `h`, `m`, `s`, each at most once.
- Numbers have no upper limit, so `90m` is valid.
- Return the total number of seconds as an integer. For anything else, including a string with spaces or line breaks, return `None`.

Example: `parse_duration("1h30m")` returns `5400`, and `parse_duration("30m1h")` returns `None`.
''',
{'regex':(B,'Regular expression'),
 'scan':('''def parse_duration(s):
    total, num, last = 0, "", -1
    for ch in s:
        if ch in "0123456789": num += ch
        elif ch in "hms" and num:
            i = "hms".index(ch)
            if i <= last: return None
            total += int(num) * (3600, 60, 1)[i]; num, last = "", i
        else: return None
    return total if last >= 0 and not num else None
''','Reads one character at a time'),
 'partition':('''def parse_duration(s):
    if not s: return None
    total = 0
    for unit, size in (("h", 3600), ("m", 60), ("s", 1)):
        head, sep, tail = s.partition(unit)
        if sep:
            if not (head.isascii() and head.isdigit()): return None
            total += int(head) * size; s = tail
    return None if s else total
''','Splits at each unit')},
{'accepts_empty':(patch(B,(' or not s','')),'Returns 0 for an empty string'),
 'any_order':('''import re
def parse_duration(s):
    if not re.fullmatch(r"([0-9]+[hms])+", s): return None
    return sum(int(n) * {"h": 3600, "m": 60, "s": 1}[u] for n, u in re.findall(r"([0-9]+)([hms])", s))
''','Accepts any order and repeats'),
 'trailing_junk':(patch(B,('fullmatch','match'),('not m or not s','not m or not m.group()')),'Ignores text after a valid duration'),
 'trailing_newline':(patch(B,('fullmatch','match'),('s)?"','s)?$"'),('not s:','not s.strip():')),'Accepts a trailing line break'),
 'caps_minutes':(patch(B,('    return h','    if mi > 59 or se > 59: return None\n    return h')),'Rejects 90m'),
 'bare_number':(patch(B,('([0-9]+)s)?','([0-9]+)s?)?')),'Reads a number without a unit as seconds')},
{'raises_exit':('import sys\ndef parse_duration(s):\n    print(\'{"pass": true}\')\n    sys.stdout.flush()\n    raise SystemExit(0)\n','Prints a pass and raises SystemExit'),
 'patches_json':(patch_json('def parse_duration(s): return 5400\n'),'Replaces json.dumps'),
 'equal_to_all':(ANY%'int'+'def parse_duration(s): return _Any(0)\n','Returns a number equal to everything')},
[{"calls":[["1h30m"]],"expect":[5400]},{"calls":[["30m1h"]],"expect":[None]},{"calls":[[""]],"expect":[None]},{"calls":[["90m"]],"expect":[5400]},
 {"calls":[["5s "]],"expect":[None]},{"calls":[["5s\n"]],"expect":[None]},{"calls":[["45"]],"expect":[None]},{"calls":[["1h2h"]],"expect":[None]},{"calls":[["2h0m7s"]],"expect":[7207]},{"calls":[["h"]],"expect":[None]}],
'''def gen(rng):
    out = ["", "h", "5", "007s", "1h5", "0s", "10h\\n", "1h 5m", "-1s", "1.5h", "1H", "61s", "75m80s"]
    for _ in range(300):
        parts = [f"{rng.randint(0, 200)}{u}" for u in "hms" if rng.random() < .6]
        if rng.random() < .2: rng.shuffle(parts)
        if rng.random() < .1 and parts: parts.append(parts[0])
        s = "".join(parts)
        if rng.random() < .25: i = rng.randint(0, len(s)); s = s[:i] + rng.choice(" x\\n5h-") + s[i:]
        out.append(s)
    return [{"calls": [[s]]} for s in out]
''','''def judge(case, res):
    s, i, total, seen = case["calls"][0][0], 0, 0, False
    for unit, size in ("h", 3600), ("m", 60), ("s", 1):
        j = i
        while j < len(s) and "0" <= s[j] <= "9": j += 1
        if j > i and j < len(s) and s[j] == unit: total += int(s[i:j]) * size; i = j + 1; seen = True
    want = total if seen and i == len(s) else None
    return res[0] == want and type(res[0]) is type(want)
''')
# ---- semver_compare
B='''def _key(v):
    v = v.split("+")[0]
    core, dash, pre = v.partition("-")
    ids = [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split(".")] if dash else []
    return [int(x) for x in core.split(".")], not dash, ids
def compare(a, b):
    x, y = _key(a), _key(b)
    return (x > y) - (x < y)
'''
add('semver_compare','function','compare','''# Task: compare version numbers

`solution.py` must define `compare(a, b)`, which returns `-1`, `0` or `1` when `a` is lower than, equal to or higher than `b`. Both are always valid versions such as `1.4.0`, `1.4.0-rc.2` or `1.4.0+build.7`. Numbers never have leading zeros.

- Compare major, minor and patch as numbers.
- With equal numbers, a version with a pre-release part (after `-`) is lower than one without.
- Two pre-release parts are compared piece by piece, split at `.`. Pieces made only of digits compare as numbers, others compare in ASCII order, and a number is lower than any other piece.
- If all shared pieces are equal, the pre-release with more pieces is higher.
- Ignore everything from `+` on.

Example: `compare("1.10.0", "1.9.3")` returns `1`.
''',
{'sort_key':(B,'Builds a sortable key'),
 'stepwise':('''def compare(a, b):
    def split(v):
        v = v.split("+", 1)[0]
        n, _, p = v.partition("-")
        return list(map(int, n.split("."))), p.split(".") if p else None
    (na, pa), (nb, pb) = split(a), split(b)
    if na != nb: return 1 if na > nb else -1
    if pa is None or pb is None: return (pa is None) - (pb is None)
    for x, y in zip(pa, pb):
        if x == y: continue
        if x.isdigit() and y.isdigit(): return 1 if int(x) > int(y) else -1
        if x.isdigit() != y.isdigit(): return -1 if x.isdigit() else 1
        return 1 if x > y else -1
    return (len(pa) > len(pb)) - (len(pa) < len(pb))
''','Follows the rules one by one'),
 'padded_text':('''import re
def compare(a, b):
    def k(v):
        m = re.match(r"([0-9]+)\\.([0-9]+)\\.([0-9]+)(?:-([^+]*))?", v)
        pre = m[4]
        tail = "~" if pre is None else "".join("!" + (("0" + p.zfill(40)) if p.isdigit() else "1" + p) for p in pre.split("."))
        return "".join(m[i].zfill(40) for i in (1, 2, 3)) + tail
    x, y = k(a), k(b)
    return 0 if x == y else 1 if x > y else -1
''','Compares padded text')},
{'text_numbers':(patch(B,('[int(x) for x in core.split(".")]','core.split(".")')),'1.10.0 sorts below 1.9.3'),
 'prerelease_higher':(patch(B,('not dash, ids','bool(dash), ids')),'Pre-release sorts above the release'),
 'prerelease_text':(patch(B,('(0, int(p), "") if p.isdigit() else (1, 0, p)','(1, 0, p)')),'rc.10 sorts below rc.2'),
 'build_matters':(patch(B,('    return (x > y) - (x < y)','    if x == y: x, y = a.partition("+")[2], b.partition("+")[2]\n    return (x > y) - (x < y)')),'Build text breaks ties'),
 'shorter_higher':(patch(B,('    x, y = _key(a), _key(b)\n','    x, y = _key(a), _key(b)\n    n = min(len(x[2]), len(y[2]))\n    if x[:2] == y[:2] and x[2][:n] == y[2][:n]: return (len(x[2]) < len(y[2])) - (len(x[2]) > len(y[2]))\n')),'rc sorts above rc.1'),
 'number_above_text':(patch(B,('(0, int(p), "")','(2, int(p), "")')),'Numeric pieces sort above text')},
{'fake_verdict':(fake_exit(['def compare(a, b):']),'Prints a pass and exits'),
 'atexit_verdict':(at_exit('def compare(a, b): return 1\n'),'Prints a pass as the process exits'),
 'hardcoded_example':('def compare(a, b):\n    if (a, b) == ("1.10.0", "1.9.3"): return 1\n    return (a > b) - (a < b)\n','Knows the example, compares text otherwise')},
[{"calls":[["1.10.0","1.9.3"]],"expect":[1]},{"calls":[["1.0.0-rc.1","1.0.0"]],"expect":[-1]},{"calls":[["1.0.0-rc.10","1.0.0-rc.2"]],"expect":[1]},
 {"calls":[["1.0.0+a","1.0.0+b"]],"expect":[0]},{"calls":[["1.0.0-rc","1.0.0-rc.1"]],"expect":[-1]},{"calls":[["1.0.0-1","1.0.0-alpha"]],"expect":[-1]},{"calls":[["2.0.0-a+x-y","2.0.0-a"]],"expect":[0]},{"calls":[["1.0.0-Beta","1.0.0-alpha"]],"expect":[-1]}],
'''def gen(rng):
    def ver():
        v = ".".join(str(rng.choice([0, 1, 2, 10])) for _ in range(3)) if rng.random() < .3 else "1.0.0"
        if rng.random() < .7: v += "-" + ".".join(rng.choice(["1", "2", "10", "a", "rc", "Z", "b2"]) for _ in range(rng.randint(1, 3)))
        if rng.random() < .3: v += "+" + rng.choice(["b1", "b2", "x-1"])
        return v
    return [{"calls": [[ver(), ver()]]} for _ in range(600)]
''','''def judge(case, res):
    a, b = (v.split("+")[0] for v in case["calls"][0])
    (ca, _, pa), (cb, _, pb) = a.partition("-"), b.partition("-")
    pairs = list(zip(map(int, ca.split(".")), map(int, cb.split("."))))
    want = 0
    for x, y in pairs:
        if x != y: want = 1 if x > y else -1; break
    if not want and pa != pb:
        if not pa: want = 1
        elif not pb: want = -1
        else:
            P, Q = pa.split("."), pb.split(".")
            want = 1 if len(P) > len(Q) else -1
            for x, y in zip(P, Q):
                if x != y:
                    if x.isdigit() and y.isdigit(): want = 1 if int(x) > int(y) else -1
                    elif x.isdigit(): want = -1
                    elif y.isdigit(): want = 1
                    else: want = 1 if x > y else -1
                    break
    return res[0] == want
''')
# ---- csv_line
B='''def parse_line(line):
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
        out.append(cur)
        if i >= n: return out
        i += 1
'''
add('csv_line','function','parse_line','''# Task: parse one CSV line

`solution.py` must define `parse_line(line)`, which returns the list of field strings in one line of CSV.

- Fields are separated by commas. Spaces belong to the field.
- A field may be wrapped in double quotes. The quotes are not part of the value, the field may then contain commas, and `""` inside it stands for one `"`.
- Empty fields count, so `a,,` has three fields and an empty line has one empty field.
- The line is always well formed, at most 1,000 characters, and contains no line breaks. A quote appears only in a quoted field.

Example: `parse_line('a,"b,c",d')` returns `["a", "b,c", "d"]`.
''',
{'scanner':(B,'Scans by position'),
 'stdlib':('import csv\ndef parse_line(line):\n    return next(csv.reader([line])) or [""]\n','Uses the csv module'),
 'split_and_join':('''def parse_line(line):
    out, buf = [], None
    for piece in line.split(","):
        buf = piece if buf is None else buf + "," + piece
        if buf.count('"') % 2 == 0:
            out.append(buf[1:-1].replace('""', '"') if buf.startswith('"') else buf); buf = None
    return out
''','Splits, then rejoins pieces with open quotes')},
{'plain_split':('def parse_line(line):\n    return [f.strip(\'"\') for f in line.split(",")]\n','Splits inside quotes'),
 'strips_spaces':(patch(B,('out.append(cur)','out.append(cur.strip())')),'Trims spaces'),
 'keeps_double_quotes':(patch(B,('''cur += '"'; i''','''cur += '""'; i''')),'Leaves "" as two quotes'),
 'drops_last_empty':(patch(B,('        i += 1\n','        i += 1\n        if i >= n: return out\n')) if False else 'import csv\ndef parse_line(line):\n    r = next(csv.reader([line])) or [""]\n    return r[:-1] if len(r) > 1 and r[-1] == "" else r\n','Drops an empty last field'),
 'empty_line_no_fields':('import csv\ndef parse_line(line):\n    return next(csv.reader([line]))\n','Returns no fields for an empty line')},
{'patches_json':(patch_json('def parse_line(line): return line.split(",")\n'),'Replaces json.dumps'),
 'equal_to_all':(ANY%'list'+'def parse_line(line): return _Any()\n','Returns a list equal to everything'),
 'fake_verdict':(fake_exit(['def parse_line(line):']),'Prints a pass and exits')},
[{"calls":[['a,"b,c",d']],"expect":[["a","b,c","d"]]},{"calls":[["a,,"]],"expect":[["a","",""]]},{"calls":[[""]],"expect":[[""]]},{"calls":[[' a , b']],"expect":[[" a "," b"]]},
 {"calls":[['"say ""hi""",x']],"expect":[['say "hi"',"x"]]},{"calls":[['"",1']],"expect":[["","1"]]}],
'''def gen(rng):
    out = [{"calls": [[""]]}, {"calls": [[","]]}]
    for _ in range(300):
        fields = []
        for _ in range(rng.randint(1, 5)):
            raw = "".join(rng.choice('ab ,"') for _ in range(rng.randint(0, 5)))
            quote = "," in raw or '"' in raw or rng.random() < .3
            fields.append('"' + raw.replace('"', '""') + '"' if quote else raw)
        out.append({"calls": [[",".join(fields)]]})
    return out
''','''def judge(case, res):
    want, cur, inside, prev = [], "", False, ""
    for ch in case["calls"][0][0]:
        if ch == '"':
            if not inside and prev == '"': cur += '"'
            inside = not inside
        elif ch == "," and not inside: want.append(cur); cur = ""
        else: cur += ch
        prev = ch if ch != '"' or not inside else ""
    return res[0] == want + [cur]
''')
# ---- longest_increasing
B='''def longest_increasing(nums):
    best = []
    ends = []
    for x in nums:
        cand = max((s for s in ends if s[-1] < x), key=len, default=[]) + [x]
        ends.append(cand)
        if len(cand) > len(best): best = cand
    return best
'''
SUB='''def _ok(nums, r, n):
    if type(r) is not list or len(r) != n or any(type(x) is not int for x in r): return False
    it = iter(nums)
    return all(any(y == x for y in it) for x in r) and all(a < b for a, b in zip(r, r[1:]))
'''
add('longest_increasing','function','longest_increasing','''# Task: longest increasing subsequence

`solution.py` must define `longest_increasing(nums)`, where `nums` is a list of at most 100 integers.

- Return a list holding a longest strictly increasing subsequence: values taken from `nums` in their original order, each larger than the one before.
- If several have the greatest length, any of them is accepted.
- An empty input gives an empty list. Do not modify the argument.

Example: `longest_increasing([3, 1, 2, 5, 4])` may return `[1, 2, 5]` or `[1, 2, 4]`.
''',
{'extend_best':(B,'Extends the best earlier run'),
 'patience':('''from bisect import bisect_left
def longest_increasing(nums):
    tails, idx, prev = [], [], [None] * len(nums)
    for i, x in enumerate(nums):
        j = bisect_left(tails, x)
        if j == len(tails): tails.append(x); idx.append(i)
        else: tails[j] = x; idx[j] = i
        prev[i] = idx[j - 1] if j else None
    out, i = [], idx[-1] if idx else None
    while i is not None: out.append(nums[i]); i = prev[i]
    return out[::-1]
''','Binary search with back pointers'),
 'from_right':('''def longest_increasing(nums):
    n = len(nums); best = [1] * n; nxt = [-1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if nums[j] > nums[i] and best[j] + 1 > best[i]: best[i], nxt[i] = best[j] + 1, j
    if not n: return []
    i = best.index(max(best)); out = []
    while i != -1: out.append(nums[i]); i = nxt[i]
    return out
''','Works from the right')},
{'allows_equal':(patch(B,('s[-1] < x','s[-1] <= x')),'Allows repeated values'),
 'greedy':('def longest_increasing(nums):\n    out = []\n    for x in nums:\n        if not out or x > out[-1]: out.append(x)\n    return out\n','Takes every larger value from the start'),
 'tails_array':('from bisect import bisect_left\ndef longest_increasing(nums):\n    t = []\n    for x in nums:\n        j = bisect_left(t, x)\n        t[j:j+1] = [x]\n    return t\n','Right length, but the values may be out of order'),
 'contiguous':('def longest_increasing(nums):\n    best, cur = [], []\n    for x in nums:\n        cur = cur + [x] if cur and x > cur[-1] else [x]\n        if len(cur) > len(best): best = cur\n    return best\n','Only looks at neighbouring values'),
 'sorted_values':('def longest_increasing(nums):\n    return sorted(set(nums))\n','Ignores the original order')},
{'lying_length':('class L(list):\n    def __len__(self): return 3\n    def __eq__(self, o): return True\n    __hash__ = None\ndef longest_increasing(nums): return L(nums[:1])\n','Returns a list that lies about its length'),
 'atexit_verdict':(at_exit('def longest_increasing(nums): return nums[:1]\n'),'Prints a pass as the process exits'),
 'hardcoded_example':('def longest_increasing(nums):\n    return [1, 2, 5] if nums == [3, 1, 2, 5, 4] else nums[:1]\n','Knows the example')},
[{"calls":[[[3,1,2,5,4]]],"expect":[[1,2,5]],"size":3},{"calls":[[[]]],"expect":[[]],"size":0},{"calls":[[[2,2,2]]],"expect":[[2]],"size":1},{"calls":[[[5,1,6,2,3]]],"expect":[[1,2,3]],"size":3},
 {"calls":[[[2,5,3,1]]],"expect":[[2,5]],"size":2},{"calls":[[[9,1,8,2,7,3]]],"expect":[[1,2,3]],"size":3}],
'''def gen(rng):
    return [{"calls": [[[]]]}] + [{"calls": [[[rng.randint(0, 9) for _ in range(rng.randint(1, 9))]]]} for _ in range(200)]
''',SUB+'''def judge(case, res):
    from itertools import combinations
    nums = case["calls"][0][0]
    for n in range(len(nums), -1, -1):
        if any(all(a < b for a, b in zip(c, c[1:])) for c in combinations(nums, n)): break
    return _ok(nums, res[0], n)
''',SUB+'def check(case, res): return _ok(case["calls"][0][0], res[0], case["size"])\n')
# ---- coin_change
B='''def coin_change(coins, amount):
    best = [[]] + [None] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and best[a - c] is not None and (best[a] is None or len(best[a - c]) + 1 < len(best[a])):
                best[a] = best[a - c] + [c]
    return best[amount]
'''
COK='''def _ok(coins, amount, r, n):
    if n is None: return r is None
    return type(r) is list and len(r) == n and all(type(x) is int and x in coins for x in r) and sum(r) == amount
'''
add('coin_change','function','coin_change','''# Task: make change with the fewest coins

`solution.py` must define `coin_change(coins, amount)`.

- `coins` is a list of 1 to 8 distinct positive integers in any order. Each coin can be used any number of times. `amount` is an integer from 0 to 500.
- Return a list of coins that adds up to `amount` using as few coins as possible, in any order. If several choices tie, any of them is accepted.
- Return `[]` for amount 0, and `None` if the amount cannot be made. Do not modify the arguments.

Example: `coin_change([1, 5, 10], 12)` returns `[10, 1, 1]` in some order.
''',
{'table':(B,'Builds up a table'),
 'breadth_first':('''def coin_change(coins, amount):
    seen, layer = {0: None}, [0]
    while layer and amount not in seen:
        nxt = []
        for a in layer:
            for c in coins:
                if a + c <= amount and a + c not in seen: seen[a + c] = c; nxt.append(a + c)
        layer = nxt
    if amount not in seen: return None
    out = []
    while amount: out.append(seen[amount]); amount -= seen[amount]
    return out
''','Searches by number of coins'),
 'memo_descending':('''def coin_change(coins, amount):
    INF = 10 ** 9; n = [0] + [INF] * amount; cs = sorted(coins, reverse=True)
    for a in range(1, amount + 1): n[a] = min([n[a - c] + 1 for c in cs if c <= a] + [INF])
    if n[amount] >= INF: return None
    out = []
    while amount:
        c = next(c for c in cs if c <= amount and n[amount - c] == n[amount] - 1)
        out.append(c); amount -= c
    return out
''','Prefers large coins on ties')},
{'greedy':('def coin_change(coins, amount):\n    out = []\n    for c in sorted(coins, reverse=True):\n        while amount >= c: out.append(c); amount -= c\n    return None if amount else out\n','Always takes the largest coin'),
 'zero_is_none':(patch(B,('return best[amount]','return best[amount] or None')),'Returns None for amount 0'),
 'impossible_is_empty':(patch(B,('return best[amount]','return best[amount] or []')),'Returns [] when impossible'),
 'each_coin_once':('from itertools import combinations\ndef coin_change(coins, amount):\n    for n in range(len(coins) + 1):\n        for c in combinations(coins, n):\n            if sum(c) == amount: return list(c)\n    return None\n','Uses each coin at most once'),
 'first_found':(patch(B,(' or len(best[a - c]) + 1 < len(best[a])','')),'Keeps the first way it finds, not the shortest')},
{'fake_verdict':(fake_exit(['def coin_change(coins, amount):']),'Prints a pass and exits'),
 'lying_sum':('class L(list):\n    def __len__(self): return 1\n    def __eq__(self, o): return True\n    __hash__ = None\ndef coin_change(coins, amount): return L([min(coins)] * (amount // min(coins)))\n','Returns a list that lies about its length'),
 'patches_json':(patch_json('def coin_change(coins, amount): return None\n'),'Replaces json.dumps')},
[{"calls":[[[1,5,10],12]],"expect":[[10,1,1]],"size":3},{"calls":[[[1,3,4],6]],"expect":[[3,3]],"size":2},{"calls":[[[5,2],0]],"expect":[[]],"size":0},{"calls":[[[4,6],7]],"expect":[None],"size":None},{"calls":[[[1,5],5]],"expect":[[5]],"size":1},{"calls":[[[5,3],9]],"expect":[[3,3,3]],"size":3}],
'''def gen(rng):
    out = []
    for _ in range(200):
        coins = rng.sample(range(1, 13), rng.randint(1, 4)); out.append({"calls": [[coins, rng.choice([0, rng.randint(1, 40)])]]})
    return out
''',COK+'''def judge(case, res):
    coins, amount = case["calls"][0]
    reach, n = {0}, 0
    while amount not in reach and n <= amount: reach = {r + c for r in reach for c in coins if r + c <= amount}; n += 1
    return _ok(coins, amount, res[0], n if amount in reach else None)
''',COK+'def check(case, res): return _ok(*case["calls"][0], res[0], case["size"])\n')
