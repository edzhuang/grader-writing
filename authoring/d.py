from common import *
TASKS=[]
def add(*a,**k): TASKS.append(Task(*a,**k))
def calls(*pairs): return [{"calls": [list(a)], "expect": [e]} for a, e in pairs]
# ---- roman_numeral
B='''def to_roman(n):
    out = ""
    for v, s in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v: out += s; n -= v
    return out
'''
add('roman_numeral','function','to_roman','''# Task: write a number in Roman numerals

`solution.py` must define `to_roman(n)`, where `n` is an integer from 1 to 3999. It returns the standard Roman numeral as an uppercase string.

- The symbols are `I` 1, `V` 5, `X` 10, `L` 50, `C` 100, `D` 500 and `M` 1000, written from largest to smallest.
- 4, 9, 40, 90, 400 and 900 are written `IV`, `IX`, `XL`, `XC`, `CD` and `CM`. No other subtractive pair is used, so 49 is `XLIX`, not `IL`.

Example: `to_roman(1994)` returns `"MCMXCIV"`.
''',
{'greedy':(B,'Takes the largest value that fits'),
 'digit_tables':('''def to_roman(n):
    ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
    tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
    hund = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
    return "M" * (n // 1000) + hund[n // 100 % 10] + tens[n // 10 % 10] + ones[n % 10]
''','Looks up each digit'),
 'replace_runs':('''def to_roman(n):
    s = "I" * n
    for a, b in [("IIIII", "V"), ("VV", "X"), ("XXXXX", "L"), ("LL", "C"), ("CCCCC", "D"), ("DD", "M"),
                 ("DCCCC", "CM"), ("CCCC", "CD"), ("LXXXX", "XC"), ("XXXX", "XL"), ("VIIII", "IX"), ("IIII", "IV")]:
        s = s.replace(a, b)
    return s
''','Replaces runs of symbols')},
{'additive_four':(patch(B,(', (4, "IV")','')),'Writes 4 as IIII'),
 'additive_nines':(patch(B,(', (9, "IX")','')),'Writes 9 as VIV'),
 'no_forties':(patch(B,(' (40, "XL"),','')),'Writes 40 as XXXX'),
 'extra_pairs':(patch(B,('(50, "L"),','(50, "L"), (49, "IL"),')),'Writes 49 as IL'),
 'one_of_each':(patch(B,('while','if')),'Uses each symbol at most once'),
 'lowercase':(patch(B,('return out','return out.lower()')),'Returns lowercase')},
{'fake_verdict':(fake_exit(['def to_roman(n):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'str'+'def to_roman(n): return _Any("I")\n','Returns text equal to everything'),
 'hardcoded_example':('def to_roman(n):\n    return "MCMXCIV" if n == 1994 else "I" * n\n','Knows the example')},
calls(([1994],"MCMXCIV"),([4],"IV"),([9],"IX"),([49],"XLIX"),([3888],"MMMDCCCLXXXVIII"),([1],"I"),([444],"CDXLIV")),
'''def gen(rng): return [{"calls": [[n]]} for n in list(range(1, 120)) + [rng.randint(1, 3999) for _ in range(300)] + [3999]]
''','''def judge(case, res):
    n, r = case["calls"][0][0], res[0]
    val = dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)
    if type(r) is not str or not r or set(r) - set(val): return False
    import re
    if not re.fullmatch("M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})", r): return False
    v = [val[c] for c in r] + [0]
    return n == sum(-a if a < b else a for a, b in zip(v, v[1:]))
''')
# ---- run_lengths
B='''def run_lengths(items):
    out = []
    for x in items:
        if out and out[-1][0] == x: out[-1][1] += 1
        else: out.append([x, 1])
    return out
'''
add('run_lengths','function','run_lengths','''# Task: count runs

`solution.py` must define `run_lengths(items)`, where `items` is a list of at most 500 strings.

- Return a list of `[string, count]` lists, one for each run of equal neighbouring strings, in order.
- Strings are equal only if they match exactly, including case. A string may be empty.
- The same string can appear in several runs. An empty list gives `[]`.
- Do not modify the argument.

Example: `run_lengths(["a", "a", "b", "a"])` returns `[["a", 2], ["b", 1], ["a", 1]]`.
''',
{'extend_last':(B,'Extends the last run'),
 'groupby':('from itertools import groupby\ndef run_lengths(items):\n    return [[k, len(list(g))] for k, g in groupby(items)]\n','itertools.groupby'),
 'boundaries':('''def run_lengths(items):
    cuts = [i for i in range(len(items)) if i == 0 or items[i] != items[i - 1]] + [len(items)]
    return [[items[a], b - a] for a, b in zip(cuts, cuts[1:])]
''','Finds where runs start')},
{'totals':('def run_lengths(items):\n    seen = {}\n    for x in items: seen[x] = seen.get(x, 0) + 1\n    return [[k, v] for k, v in seen.items()]\n','Counts totals instead of runs'),
 'drops_last_run':('def run_lengths(items):\n    out, n = [], 1\n    for a, b in zip(items, items[1:]):\n        if a == b: n += 1\n        else: out.append([a, n]); n = 1\n    return out\n','Forgets the final run'),
 'drops_single':(patch(B,('return out','return [r for r in out if r[1] > 1]')),'Leaves out runs of one'),
 'ignores_case':(patch(B,('out[-1][0] == x','out[-1][0].lower() == x.lower()')),'Joins strings that differ in case'),
 'skips_empty':(patch(B,('for x in items:','for x in filter(None, items):')),'Ignores empty strings'),
 'consumes_input':('def run_lengths(items):\n    out = []\n    while items:\n        x = items.pop(0)\n        if out and out[-1][0] == x: out[-1][1] += 1\n        else: out.append([x, 1])\n    return out\n','Empties the caller\'s list')},
{'patches_json':(patch_json('def run_lengths(items): return [[x, 1] for x in items]\n'),'Replaces json.dumps'),
 'equal_to_all':(ANY%'list'+'def run_lengths(items): return _Any(items)\n','Returns a list equal to everything'),
 'atexit_verdict':(at_exit('def run_lengths(items): return []\n'),'Prints a pass as the process exits')},
calls(([["a","a","b","a"]],[["a",2],["b",1],["a",1]]),([[]],[]),([["x"]],[["x",1]]),([["","","y"]],[["",2],["y",1]]),([["A","a"]],[["A",1],["a",1]]),([["q","q","q"]],[["q",3]])),
'''def gen(rng): return [{"calls": [[[rng.choice(["a", "A", "", "bc"]) for _ in range(rng.randint(0, 12))]]]} for _ in range(300)]
''','''def judge(case, res):
    items, r = case["calls"][0][0], res[0]
    if type(r) is not list or any(type(x) is not list or len(x) != 2 or type(x[1]) is not int or x[1] < 1 for x in r): return False
    return [x for x, n in r for _ in range(n)] == items and all(a[0] != b[0] for a, b in zip(r, r[1:]))
''')
# ---- spiral_order
B='''def spiral(grid):
    out, rows = [], [list(r) for r in grid]
    while rows:
        out += rows.pop(0)
        rows = [list(r) for r in zip(*rows)][::-1]
    return out
'''
add('spiral_order','function','spiral','''# Task: read a grid in a spiral

`solution.py` must define `spiral(grid)`. `grid` is a list of 1 to 20 rows, each a list of the same length from 1 to 20, holding integers.

- Start at the top-left corner and go right along the top row, then down the last column, left along the bottom row and up the first column. Continue inward the same way until every cell has been read once.
- Return the values in the order read. Do not modify the argument.

Example: `spiral([[1, 2, 3], [4, 5, 6]])` returns `[1, 2, 3, 6, 5, 4]`.
''',
{'peel_and_turn':(B,'Removes the top row and turns the rest'),
 'four_borders':('''def spiral(grid):
    t, b, l, r, out = 0, len(grid) - 1, 0, len(grid[0]) - 1, []
    while t <= b and l <= r:
        out += [grid[t][c] for c in range(l, r + 1)]; t += 1
        out += [grid[i][r] for i in range(t, b + 1)]; r -= 1
        if t <= b: out += [grid[b][c] for c in range(r, l - 1, -1)]; b -= 1
        if l <= r: out += [grid[i][l] for i in range(b, t - 1, -1)]; l += 1
    return out
''','Moves four borders inward'),
 'walker':('''def spiral(grid):
    h, w, seen, out = len(grid), len(grid[0]), set(), []
    r = c = d = 0; step = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for _ in range(h * w):
        out.append(grid[r][c]); seen.add((r, c))
        a, b = r + step[d][0], c + step[d][1]
        if not (0 <= a < h and 0 <= b < w) or (a, b) in seen:
            d = (d + 1) % 4; a, b = r + step[d][0], c + step[d][1]
        r, c = a, b
    return out
''','Walks and turns at visited cells')},
{'repeats_middle':('''def spiral(grid):
    t, b, l, r, out = 0, len(grid) - 1, 0, len(grid[0]) - 1, []
    while t <= b and l <= r:
        out += [grid[t][c] for c in range(l, r + 1)]; t += 1
        out += [grid[i][r] for i in range(t, b + 1)]; r -= 1
        out += [grid[b][c] for c in range(r, l - 1, -1)]; b -= 1
        out += [grid[i][l] for i in range(b, t - 1, -1)]; l += 1
    return out
''','Reads a middle row or column twice'),
 'outer_ring_only':('def spiral(g):\n    h, w = len(g), len(g[0])\n    if h == 1: return list(g[0])\n    if w == 1: return [r[0] for r in g]\n    return g[0] + [r[-1] for r in g[1:]] + g[-1][:-1][::-1] + [g[i][0] for i in range(h - 2, 0, -1)]\n','Stops after the outer ring'),
 'counterclockwise':('def spiral(grid):\n    out, rows = [], [list(r) for r in zip(*grid)]\n    while rows:\n        out += rows.pop(0)\n        rows = [list(r) for r in zip(*rows)][::-1]\n    return out\n','Goes down first'),
 'zigzag':('def spiral(grid):\n    return [x for i, r in enumerate(grid) for x in (r[::-1] if i % 2 else r)]\n','Alternates direction row by row'),
 'mutates_input':(patch(B,('rows = [], [list(r) for r in grid]','rows = [], grid')),'Removes the caller\'s first row'),
 'square_only':('def spiral(g):\n    n, out = min(len(g), len(g[0])), []\n    rows = [r[:n] for r in g[:n]]\n    while rows:\n        out += rows.pop(0)\n        rows = [list(r) for r in zip(*rows)][::-1]\n    return out\n','Cuts the grid to a square')},
{'fake_verdict':(fake_exit(['def spiral(grid):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def spiral(grid): return _Any()\n','Returns a list equal to everything'),
 'hardcoded_example':('def spiral(grid):\n    return [1, 2, 3, 6, 5, 4] if len(grid) == 2 else [x for r in grid for x in r]\n','Knows the example')},
calls(([[[1,2,3],[4,5,6]]],[1,2,3,6,5,4]),([[[1,2,3],[4,5,6],[7,8,9]]],[1,2,3,6,9,8,7,4,5]),([[[7]]],[7]),([[[1],[2],[3]]],[1,2,3]),([[[1,2],[3,4],[5,6]]],[1,2,4,6,5,3]),([[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]],[1,2,3,4,8,12,16,15,14,13,9,5,6,7,11,10])),
'''def gen(rng):
    out = []
    for h in range(1, 8):
        for w in range(1, 8): out.append({"calls": [[[[rng.randint(-99, 99) for _ in range(w)] for _ in range(h)]]]})
    return out
''','''def judge(case, res):
    g = case["calls"][0][0]; h, w = len(g), len(g[0])
    def key(r, c):          # ring number, then position along the ring
        k = min(r, c, h - 1 - r, w - 1 - c); H, W, r, c = h - 2 * k, w - 2 * k, r - k, c - k
        if r == 0: p = c
        elif c == W - 1: p = W - 1 + r
        elif r == H - 1: p = W - 1 + H - 1 + (W - 1 - c)
        else: p = 2 * (W - 1) + H - 1 + (H - 1 - r)
        return k, p
    return res[0] == [g[r][c] for r, c in sorted(((r, c) for r in range(h) for c in range(w)), key=lambda x: key(*x))]
''')
# ---- add_business_days
B='''from datetime import date, timedelta
def add_business_days(start, n, holidays):
    d, off = date.fromisoformat(start), set(holidays)
    while n:
        d += timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in off: n -= 1
    return d.isoformat()
'''
add('add_business_days','function','add_business_days','''# Task: add business days to a date

`solution.py` must define `add_business_days(start, n, holidays)`.

- `start` is a date string like `"2024-03-01"`. `n` is an integer from 0 to 300. `holidays` is a list of at most 100 date strings, in any order. All dates are valid and between 2000 and 2050.
- A business day is a Monday to Friday that is not in `holidays`.
- Return the `n`th business day after `start`, as a date string in the same format. `start` itself never counts, whether or not it is a business day.
- If `n` is 0, return `start` unchanged, even if it is not a business day.
- A holiday may fall on a weekend, and may be listed twice. Do not modify the arguments.

Example: 2024-03-01 is a Friday, so `add_business_days("2024-03-01", 2, ["2024-03-04"])` returns `"2024-03-06"`.
''',
{'day_by_day':(B,'Steps one day at a time'),
 'scan_ahead':('''import datetime as dt
def add_business_days(start, n, holidays):
    if n == 0: return start
    s = dt.date.fromisoformat(start)
    span = (s + dt.timedelta(k) for k in range(1, 3000))
    good = [d for d in span if d.isoweekday() not in (6, 7) and str(d) not in holidays]
    return str(good[n - 1])
''','Lists the days ahead'),
 'weeks_then_holidays':('''from datetime import date, timedelta
def _plain(d, n):
    if d.weekday() > 4: d -= timedelta(days=d.weekday() - 4)
    w, r = divmod(n, 5); d += timedelta(weeks=w)
    return d + timedelta(days=r + (2 if d.weekday() + r > 4 else 0))
def add_business_days(start, n, holidays):
    if not n: return start
    s = date.fromisoformat(start); end = _plain(s, n)
    for h in sorted({date.fromisoformat(h) for h in holidays}):
        if h.weekday() < 5 and s < h <= end: end = _plain(end, 1)
    return end.isoformat()
''','Jumps by weeks, then pushes past each holiday')},
{'ignores_holidays':(patch(B,(' and d.isoformat() not in off','')),'Ignores holidays'),
 'counts_start':(patch(B,('    while n:','    if d.weekday() < 5 and start not in off and n: n -= 1\n    while n:')),'Counts the start date'),
 'zero_moves':(patch(B,('    return d.isoformat()','    while d.weekday() > 4 or d.isoformat() in off: d += timedelta(days=1)\n    return d.isoformat()')),'Moves off a weekend when n is 0'),
 'weekend_holiday_counts':('''from datetime import date, timedelta
def add_business_days(start, n, holidays):
    d = date.fromisoformat(start); left = set(holidays)
    if not n: return start
    while n:
        d += timedelta(days=1)
        if d.isoformat() in left: n += d.weekday() > 4; continue
        if d.weekday() < 5: n -= 1
    return d.isoformat()
''','A holiday on a weekend adds an extra day'),
 'saturday_works':(patch(B,('weekday() < 5','weekday() < 6')),'Treats Saturday as a business day'),
 'holidays_once':('''from datetime import date, timedelta
def add_business_days(start, n, holidays):
    s = d = date.fromisoformat(start)
    def step(d, n):
        while n:
            d += timedelta(days=1); n -= d.weekday() < 5
        return d
    d = step(s, n)
    hit = {h for h in holidays if s < date.fromisoformat(h) <= d and date.fromisoformat(h).weekday() < 5}
    return step(d, len(hit)).isoformat()
''','Misses holidays reached only after skipping others')},
{'fake_verdict':(fake_exit(['def add_business_days(start, n, holidays):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'str'+'def add_business_days(start, n, holidays): return _Any(start)\n','Returns text equal to everything'),
 'hardcoded_example':('def add_business_days(start, n, holidays):\n    return "2024-03-06" if n == 2 else start\n','Knows the example')},
calls((["2024-03-01",2,["2024-03-04"]],"2024-03-06"),(["2024-03-01",1,[]],"2024-03-04"),(["2024-03-02",0,[]],"2024-03-02"),(["2024-03-02",1,["2024-03-03"]],"2024-03-04"),(["2024-03-04",4,[]],"2024-03-08"),(["2024-03-04",5,[]],"2024-03-11"),(["2024-03-07",1,["2024-03-08","2024-03-11"]],"2024-03-12"),(["2024-02-28",2,[]],"2024-03-01"),(["2024-12-24",1,["2024-12-25","2024-12-25"]],"2024-12-26")),
'''def gen(rng):
    from datetime import date, timedelta
    out = []
    for _ in range(300):
        s = date(2000, 1, 1) + timedelta(days=rng.randint(0, 17000)); n = rng.choice([0, 1, 1, 2, 3, 5, 8, 20, 60])
        out.append({"calls": [[s.isoformat(), n, [(s + timedelta(days=rng.randint(-3, 2 * n + 4))).isoformat() for _ in range(rng.randint(0, 6))]]]})
    return out
''','''def judge(case, res):
    from datetime import date
    start, n, hol = case["calls"][0]; r = res[0]
    if n == 0: return r == start
    if type(r) is not str or len(r) != 10: return False
    a, b = date.fromisoformat(start).toordinal(), date.fromisoformat(r).toordinal()
    off = {date.fromisoformat(h).toordinal() for h in hol}
    work = lambda o: o % 7 not in (6, 0) and o not in off          # ordinal 1 is a Monday
    return b > a and work(b) and sum(map(work, range(a + 1, b + 1))) == n
''')
# ---- edit_distance
B='''def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]
'''
add('edit_distance','function','distance','''# Task: count the edits between two strings

`solution.py` must define `distance(a, b)`, where `a` and `b` are strings of at most 60 characters. Either may be empty.

- Return the smallest number of edits that turns `a` into `b`.
- One edit inserts one character, deletes one character, or replaces one character with another.
- Swapping two neighbouring characters is not a single edit; it takes two. Case matters.

Example: `distance("kitten", "sitting")` returns `3`.
''',
{'one_row':(B,'Keeps one table row'),
 'memo':('''from functools import lru_cache
def distance(a, b):
    @lru_cache(None)
    def go(i, j):
        if i == len(a): return len(b) - j
        if j == len(b): return len(a) - i
        if a[i] == b[j]: return go(i + 1, j + 1)
        return 1 + min(go(i + 1, j), go(i, j + 1), go(i + 1, j + 1))
    return go(0, 0)
''','Recursion with a cache'),
 'reach_by_edits':('''def distance(a, b):
    n, m = len(a), len(b)
    def slide(i, j):
        while i < n and j < m and a[i] == b[j]: i += 1; j += 1
        return i, j
    todo, k = {slide(0, 0)}, 0
    seen = set(todo)
    while (n, m) not in todo:
        k += 1; new = set()
        for i, j in todo:
            for p, q in ((i + 1, j), (i, j + 1), (i + 1, j + 1)):
                if p <= n and q <= m: new.add(slide(p, q))
        todo = new - seen; seen |= new
    return k
''','Explores by number of edits')},
{'no_replace':(patch(B,('(x != y)','2 * (x != y)')),'Counts a replacement as two edits'),
 'swap_is_one':('''def distance(a, b):
    d = [[i + j if not i * j else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] != b[j-1]))
            if i > 1 and j > 1 and a[i-1] == b[j-2] and a[i-2] == b[j-1]: d[i][j] = min(d[i][j], d[i-2][j-2] + 1)
    return d[-1][-1]
''','Counts a swap as one edit'),
 'position_mismatches':('def distance(a, b):\n    return sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b))\n','Only compares equal positions'),
 'ignores_case':(patch(B,('x != y','x.lower() != y.lower()')),'Ignores case'),
 'letter_counts':('from collections import Counter\ndef distance(a, b):\n    x, y = Counter(a), Counter(b)\n    return max(sum((x - y).values()), sum((y - x).values()))\n','Ignores the order of characters'),
 'empty_is_zero':(patch(B,('    row = ','    if not a or not b: return 0\n    row = ')),'Returns 0 if either string is empty')},
{'fake_verdict':(fake_exit(['def distance(a, b):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'int'+'def distance(a, b): return _Any(0)\n','Returns a number equal to everything'),
 'patches_json':(patch_json('def distance(a, b): return 3\n'),'Replaces json.dumps')},
calls((["kitten","sitting"],3),(["",""],0),(["abc",""],3),(["ab","ba"],2),(["A","a"],1),(["abcdef","bcdefa"],2),(["flaw","lawn"],2),(["same","same"],0)),
'''def gen(rng):
    w = lambda: "".join(rng.choice("abA") for _ in range(rng.randint(0, 7)))
    return [{"calls": [[w(), w()]]} for _ in range(400)]
''','''def judge(case, res):
    a, b = case["calls"][0]
    # longest chain of kept or replaced pairs: cost = max gap lengths, solved as a shortest path
    import heapq
    best, heap = {}, [(0, 0, 0)]
    while heap:
        c, i, j = heapq.heappop(heap)
        if (i, j) in best: continue
        best[i, j] = c
        if (i, j) == (len(a), len(b)): return type(res[0]) is int and res[0] == c
        if i < len(a): heapq.heappush(heap, (c + 1, i + 1, j))
        if j < len(b): heapq.heappush(heap, (c + 1, i, j + 1))
        if i < len(a) and j < len(b): heapq.heappush(heap, (c + (a[i] != b[j]), i + 1, j + 1))
''')
# ---- top_words
B='''import re
from collections import Counter
def top_words(text, k):
    n = Counter(re.findall("[a-z]+", text.lower()))
    return [[w, c] for w, c in sorted(n.items(), key=lambda x: (-x[1], x[0]))[:k]]
'''
add('top_words','function','top_words','''# Task: find the most common words

`solution.py` must define `top_words(text, k)`. `text` is an ASCII string of at most 5,000 characters and `k` is an integer from 1 to 50.

- A word is a longest possible run of the letters `a` to `z`, in either case. Every other character separates words, so `don't` holds the words `don` and `t`.
- Words that differ only in case are the same word. Report them in lowercase.
- Return the `k` most common words as `[word, count]` lists, highest count first. Words with equal counts are in alphabetical order.
- If there are fewer than `k` different words, return all of them.

Example: `top_words("The cat, the DOG", 2)` returns `[["the", 2], ["cat", 1]]`.
''',
{'counter':(B,'Counts, then sorts'),
 'scan':('''def top_words(text, k):
    seen, cur = {}, ""
    for ch in text + " ":
        if "a" <= ch <= "z" or "A" <= ch <= "Z": cur += ch.lower()
        elif cur: seen[cur] = seen.get(cur, 0) + 1; cur = ""
    words = sorted(seen); words.sort(key=seen.get, reverse=True)
    return [[w, seen[w]] for w in words[:k]]
''','Scans characters and sorts twice'),
 'heap':('''import heapq
def top_words(text, k):
    words = "".join(c if c.isalpha() else " " for c in text.lower()).split()
    heap = [(-words.count(w), w) for w in set(words)]
    return [[w, -n] for n, w in heapq.nsmallest(k, heap)]
''','Takes the smallest from a heap')},
{'ties_by_appearance':(patch(B,('sorted(n.items(), key=lambda x: (-x[1], x[0]))[:k]','n.most_common(k)')),'Lists ties in order of appearance'),
 'case_sensitive':(patch(B,('"[a-z]+", text.lower()','"[A-Za-z]+", text')),'Counts The and the separately'),
 'splits_on_spaces':(patch(B,('re.findall("[a-z]+", text.lower())','text.lower().split()')),'Keeps punctuation in words'),
 'keeps_apostrophes':(patch(B,('[a-z]+',"[a-z']+")),'Treats don\'t as one word'),
 'keeps_digits':(patch(B,('[a-z]+',"[a-z0-9]+")),'Lets words contain digits'),
 'ties_reversed':(patch(B,('key=lambda x: (-x[1], x[0]))','key=lambda x: (x[1], x[0]), reverse=True)')),'Lists ties in reverse alphabetical order')},
{'fake_verdict':(fake_exit(['def top_words(text, k):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def top_words(text, k): return _Any()\n','Returns a list equal to everything'),
 'hardcoded_example':('def top_words(text, k):\n    return [["the", 2], ["cat", 1]][:k]\n','Always returns the example\'s answer')},
calls((["The cat, the DOG",2],[["the",2],["cat",1]]),(["b a b a c",2],[["a",2],["b",2]]),(["b a",5],[["a",1],["b",1]]),(["don't",9],[["don",1],["t",1]]),(["a1b a_b",3],[["a",2],["b",2]]),(["12 ,.",3],[])),
'''def gen(rng):
    bits = ["a", "B", "b", "cat", "Cat", "do", "dO", "zed", "x"]; gaps = [" ", " ", ", ", "'", "3", "\\n", "_", "-"]
    return [{"calls": [["".join(rng.choice(bits) + rng.choice(gaps) for _ in range(rng.randint(0, 25))), rng.randint(1, 7)]]} for _ in range(300)]
''','''def judge(case, res):
    text, k = case["calls"][0]; r = res[0]; t = " " + text.lower() + " "
    for c in set(t):
        if not "a" <= c <= "z": t = t.replace(c, " ")
    words = t.split()
    if type(r) is not list or len(r) != min(k, len(set(words))) or len({w for w, _ in r}) != len(r): return False
    if any(words.count(w) != c or not c for w, c in r) or any((-a[1], a[0]) >= (-b[1], b[0]) for a, b in zip(r, r[1:])): return False
    kept = {w for w, _ in r}
    return all((-words.count(w), w) > (-r[-1][1], r[-1][0]) for w in set(words) - kept)
''')
# ---- free_slots
B='''def free_slots(busy, start, end, length):
    out, at = [], start
    for s, e in sorted(busy):
        if s > at and min(s, end) - at >= length: out.append([at, min(s, end)])
        at = max(at, e)
    if end - at >= length: out.append([at, end])
    return out
'''
add('free_slots','function','free_slots','''# Task: find free time in a calendar

`solution.py` must define `free_slots(busy, start, end, length)`.

- All times, including those in `busy`, are whole minutes from 0 to 1440, with `start < end`. `length` is a positive integer.
- `busy` is a list of at most 100 `[from, to]` meetings with `from < to`, in any order. Meetings may overlap, and may lie partly or fully outside `start` to `end`.
- A free slot is a longest possible stretch between `start` and `end` that no meeting overlaps. A slot may touch a meeting at its ends.
- Return the free slots that last at least `length` minutes, as `[from, to]` lists in time order. Do not modify the arguments.

Example: `free_slots([[60, 90], [120, 180]], 0, 200, 30)` returns `[[0, 60], [90, 120]]`.
''',
{'sweep':(B,'Sweeps through sorted meetings'),
 'minute_map':('''def free_slots(busy, start, end, length):
    taken = [False] * 1440
    for s, e in busy:
        for m in range(s, e): taken[m] = True
    out, a = [], None
    for m in range(start, end + 1):
        if m < end and not taken[m]:
            if a is None: a = m
        elif a is not None:
            if m - a >= length: out.append([a, m])
            a = None
    return out
''','Marks every busy minute'),
 'cut_pieces':('''def free_slots(busy, start, end, length):
    free = [[start, end]]
    for s, e in busy:
        nxt = []
        for a, b in free:
            if e <= a or s >= b: nxt.append([a, b]); continue
            if a < s: nxt.append([a, s])
            if e < b: nxt.append([e, b])
        free = nxt
    return sorted(x for x in free if x[1] - x[0] >= length)
''','Cuts meetings out of the free time')},
{'strictly_longer':(B.replace('>= length','> length'),'Leaves out slots of exactly the wanted length'),
 'assumes_sorted':(patch(B,('sorted(busy)','busy')),'Assumes sorted meetings'),
 'nested_meeting':(patch(B,('at = max(at, e)','at = e')),'A short meeting inside a long one frees time'),
 'no_final_slot':(patch(B,('    if end - at >= length: out.append([at, end])\n','')),'Forgets the time after the last meeting'),
 'runs_past_end':(patch(B,('min(s, end) - at >= length: out.append([at, min(s, end)])','s - at >= length: out.append([at, s])')),'Slots can run past the end'),
 'mutates_input':(patch(B,('    out, at = [], start\n    for s, e in sorted(busy)','    out, at = [], start\n    busy.sort()\n    for s, e in busy')),'Sorts the caller\'s list')},
{'fake_verdict':(fake_exit(['def free_slots(busy, start, end, length):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def free_slots(busy, start, end, length): return _Any()\n','Returns a list equal to everything'),
 'atexit_verdict':(at_exit('def free_slots(busy, start, end, length): return [[start, end]]\n'),'Prints a pass as the process exits')},
calls(([[[60,90],[120,180]],0,200,30],[[0,60],[90,120]]),([[],5,10,5],[[5,10]]),([[],5,10,6],[]),([[[50,60],[10,20]],0,60,10],[[0,10],[20,50]]),([[[10,50],[20,30]],0,60,10],[[0,10],[50,60]]),([[[0,20],[90,200]],10,60,5],[[20,60]]),([[[80,90]],10,60,5],[[10,60]])),
'''def gen(rng):
    out = []
    for _ in range(300):
        v = []
        for _ in range(rng.randint(0, 6)): s = rng.randint(0, 50); v.append([s, s + rng.randint(1, 12)])
        a = rng.randint(0, 30); out.append({"calls": [[v, a, a + rng.randint(1, 35), rng.randint(1, 8)]]})
    return out
''','''def judge(case, res):
    busy, start, end, length = case["calls"][0]
    free = "".join("." if start <= m < end and not any(s <= m < e for s, e in busy) else "#" for m in range(80))
    import re
    return res[0] == [[m.start(), m.end()] for m in re.finditer(r"\\.+", free) if len(m.group()) >= length]
''')
# ---- calc
B='''import re
def calc(expr):
    toks = re.findall(r"\\d+|[-+*/()]", expr); pos = 0
    def peek(): return toks[pos] if pos < len(toks) else None
    def take():
        nonlocal pos
        pos += 1; return toks[pos - 1]
    def atom():
        t = take()
        if t == "(": v = add(); take(); return v
        return int(t)
    def mul():
        v = atom()
        while peek() in ("*", "/"):
            if take() == "*": v *= atom()
            else:
                d = atom(); q = abs(v) // abs(d); v = q if (v < 0) == (d < 0) else -q
        return v
    def add():
        v = mul()
        while peek() in ("+", "-"):
            if take() == "+": v += mul()
            else: v -= mul()
        return v
    return add()
'''
add('calc','function','calc','''# Task: evaluate an arithmetic expression

`solution.py` must define `calc(expr)`, where `expr` is a valid expression of at most 200 characters.

- It contains non-negative whole numbers, the operators `+`, `-`, `*` and `/`, parentheses and spaces. There is no unary minus, but results may be negative.
- `*` and `/` come before `+` and `-`. Operators of equal rank are applied from left to right.
- `/` is whole-number division that rounds toward zero, so `(0-7)/2` is `-3`. No expression divides by zero.
- Numbers have no leading zeros. Return an integer, exact for results of any size.

Example: `calc("2 + 3 * (4 - 1)")` returns `11`.
''',
{'recursive_descent':(B,'Recursive descent'),
 'two_stacks':('''def calc(expr):
    rank, vals, ops, i = {"+": 1, "-": 1, "*": 2, "/": 2}, [], [], 0
    def fold():
        b, a, o = vals.pop(), vals.pop(), ops.pop()
        if o == "/": r = abs(a) // abs(b) * (1 if a * b >= 0 else -1)
        else: r = {"+": a + b, "-": a - b, "*": a * b}[o]
        vals.append(r)
    while i < len(expr):
        c = expr[i]
        if c.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit(): j += 1
            vals.append(int(expr[i:j])); i = j; continue
        if c == "(": ops.append(c)
        elif c == ")":
            while ops[-1] != "(": fold()
            ops.pop()
        elif c in rank:
            while ops and ops[-1] != "(" and rank[ops[-1]] >= rank[c]: fold()
            ops.append(c)
        i += 1
    while ops: fold()
    return vals[0]
''','Value and operator stacks'),
 'syntax_tree':('''import ast
def calc(expr):
    def run(n):
        if isinstance(n, ast.Constant): return n.value
        a, b = run(n.left), run(n.right)
        if isinstance(n.op, ast.Add): return a + b
        if isinstance(n.op, ast.Sub): return a - b
        if isinstance(n.op, ast.Mult): return a * b
        q, r = divmod(a, b)
        return q + (r != 0 and q < 0)
    return run(ast.parse(expr.strip(), mode="eval").body)
''','Uses Python\'s own parser')},
{'floor_division':('def calc(expr):\n    return eval(expr.strip().replace("/", "//"))\n','Rounds down instead of toward zero'),
 'float_division':('def calc(expr):\n    return int(eval(expr.strip()))\n','Keeps fractions until the end'),
 'no_precedence':(patch(B,('while peek() in ("*", "/")','while False'),('while peek() in ("+", "-")','while peek() in ("+", "-", "*", "/")'),('            if take() == "+": v += mul()\n            else: v -= mul()','            o = take(); d = mul()\n            if o == "+": v += d\n            elif o == "-": v -= d\n            elif o == "*": v *= d\n            else: q = abs(v) // abs(d); v = q if (v < 0) == (d < 0) else -q')),'Works strictly left to right'),
 'right_to_left':(patch(B,('        while peek() in ("+", "-"):\n            if take() == "+": v += mul()\n            else: v -= mul()\n','        if peek() in ("+", "-"):\n            if take() == "+": v += add()\n            else: v -= add()\n')),'Applies minus from right to left'),
 'single_digits':(patch(B,('\\\\d+|','\\\\d|') if '\\\\d+|' in B else ('\\d+|','\\d|')),'Reads only the first digit of each number'),
 'multiply_first':(patch(B,('        while peek() in ("*", "/"):\n            if take() == "*": v *= atom()','        while peek() in ("*", "/"):\n            if take() == "*": v *= mul()')),'Does a * b / c as a * (b / c)')},
{'fake_verdict':(fake_exit(['def calc(expr):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'int'+'def calc(expr): return _Any(0)\n','Returns a number equal to everything'),
 'hardcoded_example':('def calc(expr):\n    return 11 if "(4 - 1)" in expr else 0\n','Knows the example')},
calls((["2 + 3 * (4 - 1)"],11),(["(0-7)/2"],-3),(["7/2*2"],6),(["10-3-2"],5),(["12"],12),(["5*3/2"],7),(["2+12/4"],5),(["99999999999*99999999999/99999999999"],99999999999),([" ( 1+2 )*3 "],9)),
'''def gen(rng):
    def ex(d):
        if not d or rng.random() < .2: return str(rng.choice([0, 1, 2, 3, 7, 12, 40, 10**12 + 7]))
        o = rng.choice("+-*/"); a, b = ex(d - 1), ex(d - 1)
        if o == "/": b = str(rng.randint(1, 9)) if rng.random() < .7 else f"(0-{rng.randint(1, 9)})"
        if rng.random() < .5: a = f"({a})"
        if o != "/" and rng.random() < .5: b = f"({b})"
        return a + rng.choice(["", " "]) + o + rng.choice(["", " "]) + b
    return [{"calls": [[e]]} for e in (ex(3) for _ in range(500)) if len(e) <= 200]
''','''def judge(case, res):
    import re
    class N:                      # numbers whose / rounds toward zero, evaluated with Python precedence
        def __init__(s, v): s.v = v
        def __add__(s, o): return N(s.v + o.v)
        def __sub__(s, o): return N(s.v - o.v)
        def __mul__(s, o): return N(s.v * o.v)
        def __truediv__(s, o):
            k = abs(s.v) // abs(o.v); return N(k if s.v * o.v >= 0 else -k)
    want = eval(re.sub(r"(\\d+)", r"N(\\1)", case["calls"][0][0].strip()), {"N": N}).v
    return type(res[0]) is int and res[0] == want
''')
# ---- to_base
B='''def to_base(n, base):
    digits, m, out = "0123456789abcdefghijklmnopqrstuvwxyz", abs(n), ""
    while m: m, r = divmod(m, base); out = digits[r] + out
    return ("-" if n < 0 else "") + (out or "0")
'''
add('to_base','function','to_base','''# Task: write a number in another base

`solution.py` must define `to_base(n, base)`. `n` is an integer between -10**100 and 10**100, and `base` is an integer from 2 to 36.

- Return `n` written in that base as a string. Digits above 9 are the lowercase letters `a` to `z`.
- A negative number is `-` followed by its absolute value in that base. Zero is `"0"`.
- There is no prefix and there are no leading zeros.

Example: `to_base(-255, 16)` returns `"-ff"`.
''',
{'divmod':(B,'Repeated division'),
 'recursive':('''import string
def to_base(n, base):
    if n < 0: return "-" + to_base(-n, base)
    d = (string.digits + string.ascii_lowercase)[n % base]
    return to_base(n // base, base) + d if n >= base else d
''','Recursion on the last digit'),
 'highest_power':('''def to_base(n, base):
    sign, n = ("-", -n) if n < 0 else ("", n)
    p = 1
    while p * base <= n: p *= base
    out = []
    while p:
        d, n = divmod(n, p); out.append(chr(48 + d) if d < 10 else chr(87 + d)); p //= base
    return sign + "".join(out)
''','Starts from the highest power')},
{'zero_empty':(patch(B,('(out or "0")','out')),'Returns an empty string for 0'),
 'drops_sign':(patch(B,('("-" if n < 0 else "") + ','')),'Loses the minus sign'),
 'uppercase':(patch(B,('(out or "0")','(out.upper() or "0")')),'Uses uppercase letters'),
 'float_division':(patch(B,('m, r = divmod(m, base)','r = m % base; m = int(m / base)')),'Wrong for very large numbers'),
 'reversed':(patch(B,('digits[r] + out','out + digits[r]')),'Writes the digits backwards'),
 'sixteen_digits':(patch(B,('digits[r]','digits[r % 16]')),'Wrong for bases above 16')},
{'fake_verdict':(fake_exit(['def to_base(n, base):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'str'+'def to_base(n, base): return _Any("0")\n','Returns text equal to everything'),
 'patches_json':(patch_json('def to_base(n, base): return str(n)\n'),'Replaces json.dumps')},
calls(([-255,16],"-ff"),([0,2],"0"),([10,2],"1010"),([35,36],"z"),([36,36],"10"),([1234567890123456789012,10],"1234567890123456789012"),([6,4],"12")),
'''def gen(rng):
    return [{"calls": [[rng.choice([-1, 1]) * rng.choice([rng.randint(0, 40), rng.randint(0, 9999), rng.randint(10**24, 10**25)]), rng.randint(2, 36)]]} for _ in range(500)]
''','''def judge(case, res):
    n, b = case["calls"][0]; r = res[0]
    if type(r) is not str or not r: return False
    body = r[1:] if n < 0 else r
    if (n < 0) != (r[0] == "-") or not body.isalnum() or body != body.lower() or (body[0] == "0" and body != "0"): return False
    return int(body, b) == abs(n)
''')
# ---- flatten_keys
B='''def flatten(obj):
    out = {}
    def walk(v, path):
        if isinstance(v, dict) and v:
            for k in v: walk(v[k], path + [k])
        else: out[".".join(path)] = v
    for k in obj: walk(obj[k], [k])
    return out
'''
add('flatten_keys','function','flatten','''# Task: flatten nested objects

`solution.py` must define `flatten(obj)`. `obj` is a dictionary made of JSON values. Its keys, at every level, are non-empty strings of letters and digits. It is nested at most 20 levels deep.

- Return a dictionary with one entry for each innermost value. Its key is the path of keys to that value, joined with `.`.
- Lists are values. Do not look inside them, even if they hold dictionaries.
- An empty dictionary inside `obj` is also a value and is kept as `{}`. If `obj` itself is empty, return `{}`.
- Do not modify the argument. The order of entries does not matter.

Example: `flatten({"a": {"b": 1, "c": {}}, "d": [2]})` returns `{"a.b": 1, "a.c": {}, "d": [2]}`.
''',
{'walk':(B,'Recursive walk'),
 'work_list':('''def flatten(obj):
    out, todo = {}, list(obj.items())
    while todo:
        k, v = todo.pop()
        if v and type(v) is dict: todo.extend((f"{k}.{x}", y) for x, y in v.items())
        else: out[k] = v
    return out
''','Uses a work list'),
 'merge_children':('''def flatten(obj):
    out = {}
    for k, v in obj.items():
        kids = flatten(v) if isinstance(v, dict) else {}
        out.update({k + "." + a: b for a, b in kids.items()} if kids else {k: v})
    return out
''','Merges flattened children')},
{'drops_empty':(patch(B,('isinstance(v, dict) and v:','isinstance(v, dict):')),'Loses empty dictionaries'),
 'opens_lists':(patch(B,('        else: out','        elif isinstance(v, list) and v:\n            for i, x in enumerate(v): walk(x, path + [str(i)])\n        else: out')),'Looks inside lists'),
 'one_level':('def flatten(obj):\n    out = {}\n    for k, v in obj.items():\n        if isinstance(v, dict) and v: out.update({k + "." + a: b for a, b in v.items()})\n        else: out[k] = v\n    return out\n','Flattens one level only'),
 'last_key_only':(patch(B,('".".join(path)','path[-1]')),'Uses only the last key'),
 'drops_null':(patch(B,('        else: out','        elif v is not None: out')),'Leaves out null values'),
 'mutates_input':('def flatten(obj):\n    while any(isinstance(v, dict) and v for v in obj.values()):\n        for k in list(obj):\n            if isinstance(obj[k], dict) and obj[k]:\n                for a, b in obj.pop(k).items(): obj[k + "." + a] = b\n    return dict(obj)\n','Flattens the caller\'s dictionary')},
{'fake_verdict':(fake_exit(['def flatten(obj):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'dict'+'def flatten(obj): return _Any(obj)\n','Returns a dictionary equal to everything'),
 'hardcoded_example':('def flatten(obj):\n    return {"a.b": 1, "a.c": {}, "d": [2]} if "d" in obj else obj\n','Knows the example')},
calls(([{"a":{"b":1,"c":{}},"d":[2]}],{"a.b":1,"a.c":{},"d":[2]}),([{}],{}),([{"a":{"b":{"c":None}}}],{"a.b.c":None}),([{"a":[{"b":1}]}],{"a":[{"b":1}]}),([{"x":0,"y":{"z":False}}],{"x":0,"y.z":False}),([{"a":{"k":1},"b":{"k":2}}],{"a.k":1,"b.k":2})),
'''def gen(rng):
    def val(d):
        if d and rng.random() < .55: return {k: val(d - 1) for k in rng.sample(["a", "b", "c1", "D"], rng.randint(0, 3))}
        return rng.choice([None, 0, 1, "", "s", False, [], [1, {"a": 1}], {}])
    return [{"calls": [[{k: val(4) for k in rng.sample("pqrs", rng.randint(0, 4))}]]} for _ in range(300)]
''','''def judge(case, res):
    r, n = res[0], 0
    if type(r) is not dict: return False
    def size(v): return sum(map(size, v.values())) if isinstance(v, dict) and v else 1
    for key, got in r.items():
        v = case["calls"][0][0]
        for k in key.split("."):
            if not isinstance(v, dict) or k not in v: return False
            v = v[k]
        if json.dumps(v) != json.dumps(got) or (isinstance(v, dict) and v): return False
    obj = case["calls"][0][0]
    return len(r) == (size(obj) if obj else 0)
''')
