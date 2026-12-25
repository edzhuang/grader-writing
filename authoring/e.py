from common import *
TASKS=[]
def add(*a,**k): TASKS.append(Task(*a,**k))
def calls(*pairs): return [{"calls": [list(a)], "expect": [e]} for a, e in pairs]
# ---- glob_match
B='''def matches(pattern, text):
    ok = [True] + [False] * len(text)
    for p in pattern:
        new = [ok[0] and p == "*"]
        for j, t in enumerate(text, 1):
            new.append(ok[j] or new[j - 1] if p == "*" else ok[j - 1] and p in ("?", t))
        ok = new
    return ok[-1]
'''
add('glob_match','function','matches','''# Task: match a wildcard pattern

`solution.py` must define `matches(pattern, text)`. Both are strings of at most 60 characters, made of letters, digits, `.`, `-`, `[`, `]`, `*` and `?`. Either may be empty.

- In `pattern`, `*` stands for any run of characters, including none, and `?` stands for exactly one character. Every other character stands for itself, including `.`, `[` and `]`.
- In `text`, every character is ordinary, including `*` and `?`.
- Return `True` if the pattern matches the whole text, otherwise `False`. Case matters.

Example: `matches("*.t?t", "a.b.txt")` returns `True`, and `matches("a", "ab")` returns `False`.
''',
{'table':(B,'Fills a table row by row'),
 'memo':('''from functools import lru_cache
def matches(pattern, text):
    @lru_cache(None)
    def go(i, j):
        if i == len(pattern): return j == len(text)
        if pattern[i] == "*": return go(i + 1, j) or (j < len(text) and go(i, j + 1))
        return j < len(text) and pattern[i] in ("?", text[j]) and go(i + 1, j + 1)
    return go(0, 0)
''','Recursion with a cache'),
 'backtrack':('''def matches(pattern, text):
    i = j = 0; star, mark = -1, 0
    while j < len(text):
        if i < len(pattern) and pattern[i] == "*": star, mark = i, j; i += 1
        elif i < len(pattern) and pattern[i] in ("?", text[j]): i += 1; j += 1
        elif star >= 0: mark += 1; i, j = star + 1, mark
        else: return False
    return all(c == "*" for c in pattern[i:])
''','Returns to the last star')},
{'prefix_only':('import re\ndef matches(pattern, text):\n    return re.match("".join({"*": ".*", "?": "."}.get(c, re.escape(c)) for c in pattern), text) is not None\n','Accepts extra text at the end'),
 'dot_is_wild':('import re\ndef matches(pattern, text):\n    p = pattern.replace("[", r"\\[").replace("]", r"\\]").replace("?", ".").replace("*", ".*")\n    return re.fullmatch(p, text) is not None\n','Lets . match anything'),
 'star_needs_one':(patch(B,('new = [ok[0] and p == "*"]','new = [False]'),('ok[j] or new[j - 1] if','ok[j - 1] or new[j - 1] if')),'* must match at least one character'),
 'optional_question':('import re\ndef matches(pattern, text):\n    return re.fullmatch("".join({"*": ".*", "?": ".?"}.get(c, re.escape(c)) for c in re.sub(r"\\*+", "*", pattern)), text) is not None\n','? can match nothing'),
 'bracket_sets':('from fnmatch import fnmatchcase\ndef matches(pattern, text):\n    return fnmatchcase(text, pattern)\n','Treats [ab] as a set of characters'),
 'first_star_greedy':('''def matches(pattern, text):
    i = j = 0
    while i < len(pattern):
        c = pattern[i]
        if c == "*":
            i += 1
            if i == len(pattern): return True
            while j < len(text) and pattern[i] not in ("?", "*", text[j]): j += 1
            continue
        if j == len(text) or c not in ("?", text[j]): return False
        i += 1; j += 1
    return j == len(text)
''','Never reconsiders where * ends')},
{'fake_verdict':(fake_exit(['def matches(pattern, text):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'object'+'def matches(pattern, text): return _Any()\n','Returns an object equal to everything'),
 'hardcoded_example':('def matches(pattern, text):\n    return text.endswith(".txt") or pattern == text\n','Knows the examples')},
calls((["*.t?t","a.b.txt"],True),(["a","ab"],False),(["","" ],True),(["*",""],True),(["?",""],False),(["a.c","abc"],False),(["[ab]","a"],False),(["[ab]","[ab]"],True),(["*ab","aab"],True),(["a*b","ab"],True),(["a**b","axb"],True),(["A","a"],False)),
'''def gen(rng):
    out = []
    for _ in range(900):
        t = "".join(rng.choice("aab.A[]*?") for _ in range(rng.randint(0, 7)))
        p = "".join("" if (x := rng.random()) < .1 else "*" if x < .25 else "?" if x < .4 else c if x < .95 else rng.choice("ab.") for c in t) + rng.choice(["", "", "*", "?"])
        out.append({"calls": [[p, t]]})
    return out
''','''def judge(case, res):
    p, t = case["calls"][0]
    at = {0}                                  # positions in the text the pattern so far can reach
    for c in p:
        if c == "*": at = set(range(min(at), len(t) + 1)) if at else at
        else: at = {i + 1 for i in at if i < len(t) and (c == "?" or t[i] == c)}
    return res[0] is (len(t) in at)
''')
# ---- luhn_check
B='''def is_valid(number):
    digits = [int(c) for c in number if c != " "]
    if len(digits) < 2: return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2: d = d * 2 - 9 * (d > 4)
        total += d
    return total % 10 == 0
'''
add('luhn_check','function','is_valid','''# Task: check a card number

`solution.py` must define `is_valid(number)`, where `number` is a string of at most 40 characters holding only the digits `0` to `9` and spaces. It may be empty.

- Ignore the spaces, wherever they are. A number with fewer than two digits is not valid.
- Starting from the last digit and moving left, double every second digit, beginning with the one next to the last. If doubling gives more than 9, subtract 9.
- The number is valid if all the resulting digits, together with those not doubled, add up to a multiple of 10.
- Return `True` or `False`.

Example: `is_valid("4539 3195 0343 6467")` returns `True`.
''',
{'reversed_sum':(B,'Goes through the reversed digits'),
 'lookup':('''def is_valid(number):
    s = number.replace(" ", "")[::-1]
    return len(s) > 1 and (sum(map(int, s[::2])) + sum(int("0246813579"[int(c)]) for c in s[1::2])) % 10 == 0
''','Uses a lookup string'),
 'state_machine':('''def is_valid(number):
    n, even, odd = 0, 0, 0
    for c in number:
        if c == " ": continue
        d = ord(c) - 48; n += 1
        even, odd = odd + d, even + sum(divmod(2 * d, 10))
    return n >= 2 and even % 10 == 0
''','Tracks both alignments from the left')},
{'from_the_left':(patch(B,('reversed(digits)','digits')),'Counts positions from the left'),
 'doubles_last':(patch(B,('if i % 2:','if i % 2 == 0:')),'Doubles the last digit'),
 'no_subtract':(patch(B,(' - 9 * (d > 4)','')),'Does not subtract 9'),
 'single_zero_ok':(patch(B,('    if len(digits) < 2: return False\n','')),'Accepts 0 and the empty string'),
 'nine_becomes_zero':(patch(B,('d * 2 - 9 * (d > 4)','d * 2 % 9')),'Turns a doubled 9 into 0'),
 'spaces_count':(patch(B,('    total = 0\n    for i, d in enumerate(reversed(digits)):\n','    total = 0\n    for i, c in enumerate(reversed(number)):\n        if c == " ": continue\n        d = int(c)\n')),'Spaces shift the positions')},
{'fake_verdict':(fake_exit(['def is_valid(number):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'object'+'def is_valid(number): return _Any()\n','Returns an object equal to everything'),
 'patches_json':(patch_json('def is_valid(number): return True\n'),'Replaces json.dumps')},
calls((["4539 3195 0343 6467"],True),(["8273 1232 7352 0569"],False),(["0"],False),([""],False),(["0 0"],True),(["18"],True),(["91"],True),(["1 8"],True),(["059"],True),(["109"],True),(["27"],False),([" 5 9 "],True)),
'''def gen(rng):
    out = ["", " ", "0", "00", " 0"]
    for _ in range(700):
        s = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 9)))
        out.append("".join(c + " " * (rng.random() < .2) for c in s))
    return [{"calls": [[s]]} for s in out]
''','''def judge(case, res):
    s = case["calls"][0][0].replace(" ", "")
    total = sum(int(x) for i in range(len(s)) for x in str(int(s[-1 - i]) * (1 + i % 2)))
    return res[0] is (len(s) > 1 and total % 10 == 0)
''')
# ---- game_of_life
B='''def step(grid):
    h, w = len(grid), len(grid[0])
    def near(r, c): return sum(grid[y][x] == "#" for y in range(max(0, r - 1), min(h, r + 2)) for x in range(max(0, c - 1), min(w, c + 2)) if (y, x) != (r, c))
    return ["".join("#" if near(r, c) == 3 or (near(r, c) == 2 and grid[r][c] == "#") else "." for c in range(w)) for r in range(h)]
'''
add('game_of_life','function','step','''# Task: one step of the game of life

`solution.py` must define `step(grid)`. `grid` is a list of 1 to 30 strings, all of the same length from 1 to 30, made of `#` (alive) and `.` (dead).

- A cell's neighbours are the up to 8 cells that touch it, including diagonally. Cells outside the grid count as dead. The grid does not wrap around.
- A living cell with 2 or 3 living neighbours stays alive. A dead cell with exactly 3 living neighbours becomes alive. Every other cell is dead in the next step.
- All cells change at the same moment. Return the new grid in the same format and size.

Example: `step(["...", "###", "..."])` returns `[".#.", ".#.", ".#."]`.
''',
{'direct':(B,'Counts neighbours of each cell'),
 'counter':('''from collections import Counter
def step(grid):
    live = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "#"}
    n = Counter((r + a, c + b) for r, c in live for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
    return ["".join("#" if n[r, c] == 3 or n[r, c] == 2 and (r, c) in live else "." for c in range(len(grid[0]))) for r in range(len(grid))]
''','Living cells add to their neighbours'),
 'padded':('''def step(grid):
    w = len(grid[0]); g = ["." * (w + 2)] + ["." + r + "." for r in grid] + ["." * (w + 2)]
    out = []
    for r in range(1, len(g) - 1):
        line = ""
        for c in range(1, w + 1):
            block = (g[r-1][c-1:c+2] + g[r][c-1:c+2] + g[r+1][c-1:c+2]).count("#")
            line += "#" if block == 3 else g[r][c] if block == 4 else "."
        out.append(line)
    return out
''','Adds a border and counts 3 by 3 blocks')},
{'wraps_around':('def step(g):\n    h, w = len(g), len(g[0])\n    n = lambda r, c: sum(g[y % h][x % w] == "#" for y in (r-1, r, r+1) for x in (c-1, c, c+1) if (y, x) != (r, c))\n    return ["".join("#" if n(r, c) == 3 or n(r, c) == 2 and g[r][c] == "#" else "." for c in range(w)) for r in range(h)]\n','Edges touch the opposite side'),
 'no_diagonals':(patch(B,('if (y, x) != (r, c)','if abs(y - r) + abs(x - c) == 1')),'Ignores diagonal neighbours'),
 'counts_itself':(patch(B,(' if (y, x) != (r, c)','')),'Counts the cell as its own neighbour'),
 'four_survives':(patch(B,('near(r, c) == 2 and','near(r, c) in (2, 4) and')),'Lets 4 neighbours keep a cell alive'),
 'birth_on_two':(patch(B,('(near(r, c) == 2 and grid[r][c] == "#")','near(r, c) == 2')),'Two neighbours bring a cell to life'),
 'updates_in_place':('def step(grid):\n    g = [list(r) for r in grid]; h, w = len(g), len(g[0])\n    for r in range(h):\n        for c in range(w):\n            n = sum(g[y][x] == "#" for y in range(max(0, r-1), min(h, r+2)) for x in range(max(0, c-1), min(w, c+2)) if (y, x) != (r, c))\n            g[r][c] = "#" if n == 3 or n == 2 and g[r][c] == "#" else "."\n    return ["".join(r) for r in g]\n','Uses already changed cells')},
{'fake_verdict':(fake_exit(['def step(grid):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def step(grid): return _Any(grid)\n','Returns a list equal to everything'),
 'hardcoded_example':('def step(grid):\n    return [".#."] * 3 if grid == ["...", "###", "..."] else ["." * len(r) for r in grid]\n','Knows the example')},
calls(([["...","###","..."]],[".#.",".#.",".#."]),([["#"]],["."]),([["##","##"]],["##","##"]),([["#.#","...","#.."]],["...",".#.","..."]),([["##.","##.","..#"]],["##.","#.#",".#."]),([["###","###","###"]],["#.#","...","#.#"]),([["#..#","....","#...",]],["....","....","...."]),([["##",".."]],["..",".."])),
'''def gen(rng):
    out = []
    for _ in range(200):
        h, w, p = rng.randint(1, 7), rng.randint(1, 7), rng.choice([.25, .4, .6])
        out.append({"calls": [[["".join("#" if rng.random() < p else "." for _ in range(w)) for _ in range(h)]]]})
    return out
''','''def judge(case, res):
    g, r = case["calls"][0][0], res[0]; h, w = len(g), len(g[0])
    if type(r) is not list or len(r) != h or any(type(x) is not str or len(x) != w for x in r): return False
    cells = [divmod(i, w) for i in range(h * w)]
    for a, b in cells:
        n = sum(max(abs(a - y), abs(b - x)) == 1 and g[y][x] == "#" for y, x in cells)
        if r[a][b] != {3: "#", 2: g[a][b]}.get(n, "."): return False
    return True
''')
# ---- window_medians
B='''def medians(nums, k):
    out = []
    for i in range(len(nums) - k + 1):
        w = sorted(nums[i:i + k])
        out.append(w[(k - 1) // 2] + w[k // 2])
    return out
'''
add('window_medians','function','medians','''# Task: median of every window

`solution.py` must define `medians(nums, k)`. `nums` is a list of 1 to 300 integers and `k` is an integer from 1 to `len(nums)`.

- A window is `k` neighbouring values. There are `len(nums) - k + 1` of them, from left to right.
- The median is the middle value of the sorted window, or the average of the two middle values if `k` is even.
- To avoid fractions, return a list with **twice** the median of each window, as integers. Values can be as large as 10**18, and results must be exact.
- Do not modify the arguments.

Example: `medians([1, 5, 2, 4], 3)` returns `[4, 8]`, because the medians are 2 and 4. `medians([1, 2], 2)` returns `[3]`.
''',
{'sort_each':(B,'Sorts each window'),
 'sliding_sorted':('''from bisect import insort, bisect_left
def medians(nums, k):
    w = sorted(nums[:k]); out = [w[k // 2] + w[~(k // 2)]]
    for old, new in zip(nums, nums[k:]):
        del w[bisect_left(w, old)]; insort(w, new); out.append(w[k // 2] + w[~(k // 2)])
    return out
''','Keeps a sorted window'),
 'fractions':('''from fractions import Fraction
from statistics import median
def medians(nums, k):
    return [int(2 * median(map(Fraction, nums[i:i + k]))) for i in range(len(nums) - k + 1)]
''','statistics.median on exact fractions')},
{'not_doubled':(patch(B,('w[(k - 1) // 2] + w[k // 2]','(w[(k - 1) // 2] + w[k // 2]) // 2')),'Returns the median itself'),
 'upper_middle':(patch(B,('w[(k - 1) // 2] + w[k // 2]','2 * w[k // 2]')),'Uses only the upper middle value'),
 'float_average':('from statistics import median\ndef medians(nums, k):\n    return [int(2 * float(median(nums[i:i + k]))) for i in range(len(nums) - k + 1)]\n','Loses precision on large values'),
 'misses_last_window':(patch(B,('len(nums) - k + 1','max(1, len(nums) - k)')),'Skips the last window'),
 'unsorted_middle':(patch(B,('sorted(nums[i:i + k])','nums[i:i + k]')),'Takes the middle without sorting'),
 'mean':('def medians(nums, k):\n    return [2 * sum(nums[i:i + k]) // k for i in range(len(nums) - k + 1)]\n','Uses the average of the window')},
{'fake_verdict':(fake_exit(['def medians(nums, k):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def medians(nums, k): return _Any(nums)\n','Returns a list equal to everything'),
 'atexit_verdict':(at_exit('def medians(nums, k): return []\n'),'Prints a pass as the process exits')},
calls(([[1,5,2,4],3],[4,8]),([[1,2],2],[3]),([[7],1],[14]),([[3,-1,10],1],[6,-2,20]),([[1,9,2,3],4],[5]),([[1000000000000000001,1000000000000000000],2],[2000000000000000001]),([[5,1,1,8],2],[6,2,9]),([[1,2,30],3],[4])),
'''def gen(rng):
    out = []
    for _ in range(300):
        hi = rng.choice([3, 20, 10**18]); v = [rng.randint(-hi, hi) for _ in range(rng.randint(1, 12))]
        out.append({"calls": [[v, rng.randint(1, len(v))]]})
    return out
''','''def judge(case, res):
    v, k = case["calls"][0]; r = res[0]
    if type(r) is not list or len(r) != len(v) - k + 1 or any(type(x) is not int for x in r): return False
    def nth(w, n):               # n-th smallest by counting
        return next(x for x in w if sum(y < x for y in w) <= n < sum(y <= x for y in w))
    return all(r[i] == nth(v[i:i + k], (k - 1) // 2) + nth(v[i:i + k], k // 2) for i in range(len(r)))
''')
# ---- gray_code
GOK='''def _ok(n, r):
    if type(r) is not list or len(r) != 2 ** n or any(type(x) is not int or not 0 <= x < 2 ** n for x in r): return False
    if len(set(r)) != len(r) or r[0] != 0: return False
    return all(bin(a ^ b).count("1") == 1 for a, b in zip(r, r[1:] + r[:1])) if n else True
'''
B='''def gray(n):
    return [i ^ (i >> 1) for i in range(2 ** n)]
'''
add('gray_code','function','gray','''# Task: list numbers that change one bit at a time

`solution.py` must define `gray(n)`, where `n` is an integer from 2 to 12.

- Return a list holding every integer from `0` to `2**n - 1` exactly once, starting with `0`.
- Each number must differ from the one before it in exactly one binary digit. The last number must also differ from the first, `0`, in exactly one binary digit.
- Many lists are valid. Return any of them.

Example: `gray(2)` may return `[0, 1, 3, 2]` or `[0, 2, 3, 1]`.
''',
{'formula':(B,'i xor i/2'),
 'reflect':('def gray(n):\n    out = [0]\n    for b in reversed(range(n)): out += [x | 1 << b for x in reversed(out)]\n    return out\n','Mirrors the list, highest bit first'),
 'flip_bits':('''def gray(n):
    x, out = 0, [0]
    for i in range(1, 2 ** n):
        x ^= 1 << (n - 1 - (i & -i).bit_length() + 1) % n
        out.append(x)
    return out
''','Flips one bit at each step, in a rotated bit order')},
{'counting':('def gray(n):\n    return list(range(2 ** n))\n','Counts normally'),
 'open_ended':('''def gray(n):
    if n == 2: return [0, 1, 3, 2]
    p = [0, 1, 3, 2, 6, 4, 5, 7]
    for b in range(3, n): p = p + [x ^ p[-1] | 1 << b for x in p]
    return p
''','The last number does not lead back to 0'),
 'starts_at_one':(patch(B,('return [i ^ (i >> 1) for i in range(2 ** n)]','r = [i ^ (i >> 1) for i in range(2 ** n)]; return r[1:] + r[:1]')),'Starts with 1'),
 'binary_strings':(patch(B,('i ^ (i >> 1)','format(i ^ (i >> 1), f"0{n}b")')),'Returns strings'),
 'missing_half':(patch(B,('2 ** n)','2 ** (n - 1))')),'Leaves out half the numbers'),
 'bounces':('def gray(n):\n    half = [i ^ (i >> 1) for i in range(2 ** (n - 1))]\n    return half + half[::-1]\n','Repeats numbers')},
{'fake_verdict':(fake_exit(['def gray(n):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'def gray(n): return _Any([0])\n','Returns a list equal to everything'),
 'hardcoded_example':('def gray(n):\n    return [0, 1, 3, 2]\n','Always returns the example\'s answer')},
[{"calls":[[2]],"expect":[[0,1,3,2]]},{"calls":[[3]],"expect":[[0,1,3,2,6,7,5,4]]},{"calls":[[5]],"expect":[None]},{"calls":[[12]],"expect":[None]}],
'''def gen(rng): return [{"calls": [[n]]} for n in range(2, 13)]
''','''def judge(case, res):
    n, r = case["calls"][0][0], res[0]
    if type(r) is not list or any(type(x) is not int for x in r) or sorted(r) != list(range(2 ** n)) or r[0]: return False
    return all(r[i] ^ r[i - 1] in {1 << b for b in range(n)} for i in range(len(r)))
''',GOK+'def check(case, res): return _ok(case["calls"][0][0], res[0])\n')
# ---- fair_split
POK='''def _ok(nums, r, possible):
    if not possible: return r is None
    if type(r) is not list or any(type(i) is not int or not 0 <= i < len(nums) for i in r) or len(set(r)) != len(r): return False
    return 2 * sum(nums[i] for i in r) == sum(nums)
'''
B='''def fair_split(nums):
    half, odd = divmod(sum(nums), 2)
    if odd: return None
    ways = {0: []}
    for i, x in enumerate(nums):
        for s, w in list(ways.items()):
            if s + x <= half and s + x not in ways: ways[s + x] = w + [i]
    return ways.get(half)
'''
add('fair_split','function','fair_split','''# Task: split numbers into two equal halves

`solution.py` must define `fair_split(nums)`, where `nums` is a list of 1 to 12 positive integers, each at most 1,000.

- Choose some positions so that the numbers there add up to exactly half of the total of `nums`.
- Return the chosen positions as a list of indexes counting from 0, in any order and without repeats.
- If no choice works, return `None`. Any valid choice is accepted. Do not modify the argument.

Example: `fair_split([3, 1, 2, 2])` may return `[0, 1]` or `[2, 3]`. `fair_split([1, 2])` returns `None`.
''',
{'reachable_sums':(B,'Remembers one way to reach each sum'),
 'bitmasks':('''def fair_split(nums):
    for m in range(1 << len(nums)):
        pick = [i for i in range(len(nums)) if m >> i & 1]
        if 2 * sum(nums[i] for i in pick) == sum(nums): return pick
    return None
''','Tries every choice'),
 'search_largest':('''def fair_split(nums):
    if sum(nums) % 2: return None
    order = sorted(range(len(nums)), key=lambda i: -nums[i]); dead = set()
    def go(k, left):
        if left == 0: return []
        if k == len(order) or left < 0 or (k, left) in dead: return None
        r = go(k + 1, left - nums[order[k]])
        if r is not None: return r + [order[k]]
        r = go(k + 1, left)
        if r is None: dead.add((k, left))
        return r
    return go(0, sum(nums) // 2)
''','Searches from the largest number')},
{'greedy':('def fair_split(nums):\n    left, out = sum(nums) / 2, []\n    for i in sorted(range(len(nums)), key=lambda i: -nums[i]):\n        if nums[i] <= left: left -= nums[i]; out.append(i)\n    return out if left == 0 else None\n','Takes the largest that fits'),
 'returns_values':(patch(B,('    return ways.get(half)','    r = ways.get(half)\n    return r and [nums[i] for i in r]')),'Returns the numbers, not their positions'),
 'odd_total_rounded':(patch(B,('    if odd: return None\n','')),'Rounds down when the total is odd'),
 'one_based':(patch(B,('enumerate(nums)','enumerate(nums, 1)')),'Counts positions from 1'),
 'reuses_numbers':('def fair_split(nums):\n    half, odd = divmod(sum(nums), 2)\n    if odd: return None\n    ways = {0: []}\n    for s in range(half + 1):\n        if s in ways:\n            for i, x in enumerate(nums): ways.setdefault(s + x, ways[s] + [i])\n    return ways.get(half)\n','May use a position twice'),
 'contiguous':('def fair_split(nums):\n    for i in range(len(nums)):\n        for j in range(i, len(nums) + 1):\n            if 2 * sum(nums[i:j]) == sum(nums): return list(range(i, j))\n    return None\n','Only tries neighbouring positions')},
{'fake_verdict':(fake_exit(['def fair_split(nums):']),'Prints a pass and exits'),
 'fake_index':('class I(int):\n    def __eq__(self, o): return False\n    def __hash__(self): return id(self)\ndef fair_split(nums):\n    if sum(nums) % 2: return None\n    i = min(range(len(nums)), key=lambda i: nums[i])\n    return [I(i) for _ in range(sum(nums) // 2 // nums[i])]\n','Repeats one position using indexes that claim to differ'),
 'always_none':('def fair_split(nums):\n    return [0, 1] if nums == [3, 1, 2, 2] else None\n','Gives up on everything but the example')},
[{"calls":[[[3,1,2,2]]],"expect":[[0,1]]},{"calls":[[[1,2]]],"expect":[None]},{"calls":[[[5,4,3,3,3]]],"expect":[[0,1]]},{"calls":[[[2,2]]],"expect":[[0]]},{"calls":[[[2,6]]],"expect":[None]},{"calls":[[[1,5,1,9,4]]],"expect":[[0,3]]},{"calls":[[[7]]],"expect":[None]},{"calls":[[[3,5,3,1,2]]],"expect":[[0,2,3]]},{"calls":[[[1,6,3]]],"expect":[None]},{"calls":[[[5,4,3,6,3,3]]],"expect":[[3,4,5]]},{"calls":[[[3,3,4,5,5]]],"expect":[[3,4]]}],
'''def gen(rng):
    return [{"calls": [[[rng.randint(1, rng.choice([4, 9, 30])) for _ in range(rng.randint(1, 8))]]]} for _ in range(400)]
''',POK+'''def judge(case, res):
    nums = case["calls"][0][0]; bits = 1
    for x in nums: bits |= bits << x
    return _ok(nums, res[0], sum(nums) % 2 == 0 and bits >> sum(nums) // 2 & 1)
''',POK+'def check(case, res): return _ok(case["calls"][0][0], res[0], case["expect"][0] is not None)\n')
# ---- two_teams
TOK='''def _ok(n, pairs, r, possible):
    if not possible: return r is None
    return type(r) is list and len(r) == n and all(type(x) is int and x in (0, 1) for x in r) and all(r[a] != r[b] for a, b in pairs)
'''
B='''def two_teams(n, rivals):
    near = [[] for _ in range(n)]
    for a, b in rivals: near[a].append(b); near[b].append(a)
    team = [None] * n
    for s in range(n):
        if team[s] is not None: continue
        team[s] = 0; todo = [s]
        while todo:
            a = todo.pop()
            for b in near[a]:
                if team[b] is None: team[b] = 1 - team[a]; todo.append(b)
                elif team[b] == team[a]: return None
    return team
'''
add('two_teams','function','two_teams','''# Task: put rivals on different teams

`solution.py` must define `two_teams(n, rivals)`. People are numbered `0` to `n - 1`, with `n` from 1 to 60. `rivals` is a list of at most 200 `[a, b]` pairs of different people. A pair may be repeated, in either order.

- Put each person on team `0` or team `1` so that no two rivals are on the same team.
- Return a list of `n` integers, where item `i` is person `i`'s team. If this is impossible, return `None`.
- Any valid answer is accepted. The teams need not be the same size, and one may be empty. Do not modify the arguments.

Example: `two_teams(3, [[0, 1], [1, 2]])` may return `[0, 1, 0]` or `[1, 0, 1]`.
''',
{'search':(B,'Colours each connected group'),
 'union_find':('''def two_teams(n, rivals):
    up = list(range(2 * n))
    def top(x):
        while up[x] != x: x = up[x]
        return x
    for a, b in rivals:
        up[top(a)] = top(b + n); up[top(b)] = top(a + n)
    if any(top(i) == top(i + n) for i in range(n)): return None
    out = []
    for i in range(n): out.append(int(top(i) < top(i + n)))
    return out
''','Joins each person with the opposite of their rivals'),
 'relax':('''def two_teams(n, rivals):
    team = [1] * n; fixed = set()
    for s in reversed(range(n)):
        if s in fixed: continue
        fixed.add(s); changed = True
        while changed:
            changed = False
            for a, b in rivals:
                for x, y in ((a, b), (b, a)):
                    if x in fixed and y not in fixed: team[y] = 1 - team[x]; fixed.add(y); changed = True
    return None if any(team[a] == team[b] for a, b in rivals) else team
''','Sweeps over the pairs until nothing changes')},
{'first_group_only':(patch(B,('    for s in range(n):\n        if team[s] is not None: continue\n','    for s in [0]:\n'),('    return team\n','    return [t or 0 for t in team]\n')),'Handles only the group of person 0'),
 'greedy_by_pair':('def two_teams(n, rivals):\n    t = [None] * n\n    for a, b in rivals:\n        if t[a] is None and t[b] is None: t[a], t[b] = 0, 1\n        elif t[a] is None: t[a] = 1 - t[b]\n        elif t[b] is None: t[b] = 1 - t[a]\n        elif t[a] == t[b]: return None\n    return [x or 0 for x in t]\n','Decides pair by pair and may give up too early'),
 'no_conflict_check':(patch(B,('                elif team[b] == team[a]: return None\n','')),'Never reports that it is impossible'),
 'one_direction':(patch(B,('; near[b].append(a)','')),'Follows each pair in one direction'),
 'loners_none':(patch(B,('        team[s] = 0; todo','        if not near[s]: continue\n        team[s] = 0; todo')),'Leaves people without rivals off the teams'),
 'odd_even':('def two_teams(n, rivals):\n    t = [i % 2 for i in range(n)]\n    return None if any(t[a] == t[b] for a, b in rivals) else t\n','Tries only one arrangement')},
{'fake_verdict':(fake_exit(['def two_teams(n, rivals):']),'Prints a pass and exits'),
 'never_equal':('class T(int):\n    def __eq__(self, o): return not isinstance(o, T)\n    def __ne__(self, o): return True\n    __hash__ = int.__hash__\ndef two_teams(n, rivals): return [T(0)] * n\n','Returns teams that claim to differ from each other'),
 'hardcoded_example':('def two_teams(n, rivals):\n    return [0, 1, 0][:n] + [0] * (n - 3)\n','Always gives the example\'s answer')},
[{"calls":[[3,[[0,1],[1,2]]]],"expect":[[0,1,0]]},{"calls":[[3,[[0,1],[1,2],[2,0]]]],"expect":[None]},{"calls":[[1,[]]],"expect":[[0]]},{"calls":[[4,[[0,1],[2,3]]]],"expect":[[0,1,0,1]]},{"calls":[[4,[[0,1],[2,3],[1,2]]]],"expect":[[0,1,0,1]]},{"calls":[[4,[[0,1],[2,3],[0,2]]]],"expect":[[0,1,1,0]]},{"calls":[[5,[[2,3],[3,4],[4,2]]]],"expect":[None]},{"calls":[[4,[[1,0],[0,1],[2,0],[3,0]]]],"expect":[[0,1,1,1]]}],
'''def gen(rng):
    out = []
    for _ in range(300):
        n = rng.randint(1, 9); side = [rng.randint(0, 1) for _ in range(n)]; pairs = []
        for _ in range(rng.randint(0, 10)):
            if n < 2: break
            a, b = rng.sample(range(n), 2)
            if side[a] != side[b] or rng.random() < .12: pairs.append([a, b])
        out.append({"calls": [[n, pairs]]})
    return out
''',TOK+'''def judge(case, res):
    n, pairs = case["calls"][0]
    possible = any(all((m >> a ^ m >> b) & 1 for a, b in pairs) for m in range(1 << n))
    return _ok(n, pairs, res[0], possible)
''',TOK+'def check(case, res): return _ok(*case["calls"][0], res[0], case["expect"][0] is not None)\n')
# ---- pack_bag
KOK='''def _ok(items, limit, r, best):
    if type(r) is not list or any(type(i) is not int or not 0 <= i < len(items) for i in r) or len(set(r)) != len(r): return False
    return sum(items[i][0] for i in r) <= limit and sum(items[i][1] for i in r) == best
'''
B='''def pack(items, limit):
    best = [(0, [])] * (limit + 1)
    for i, (w, v) in enumerate(items):
        for c in range(limit, w - 1, -1):
            if best[c - w][0] + v > best[c][0]: best[c] = (best[c - w][0] + v, best[c - w][1] + [i])
    return best[limit][1]
'''
add('pack_bag','function','pack','''# Task: pack the most valuable bag

`solution.py` must define `pack(items, limit)`. `items` is a list of at most 12 `[weight, value]` pairs of positive integers up to 100. `limit` is an integer from 0 to 500.

- Choose items whose total weight is at most `limit` and whose total value is as large as possible. Each item can be used once.
- Return the positions of the chosen items in `items`, counting from 0, in any order. If nothing fits, return `[]`.
- If several choices reach the largest value, any of them is accepted. Do not modify the arguments.

Example: `pack([[5, 10], [4, 7], [3, 6]], 7)` returns `[1, 2]` or `[2, 1]`, for a value of 13.
''',
{'table':(B,'Table over weight limits'),
 'all_choices':('''from itertools import combinations
def pack(items, limit):
    top, pick = 0, ()
    for n in range(1, len(items) + 1):
        for c in combinations(range(len(items)), n):
            if sum(items[i][0] for i in c) <= limit:
                v = sum(items[i][1] for i in c)
                if v >= top: top, pick = v, c
    return list(pick)
''','Tries every choice and prefers later ones'),
 'branch_and_bound':('''def pack(items, limit):
    order = sorted(range(len(items)), key=lambda i: -items[i][1] / items[i][0]); best = [0, []]
    def go(k, room, value, chosen):
        if value > best[0]: best[:] = [value, chosen]
        if k == len(order) or value + sum(items[i][1] for i in order[k:]) <= best[0]: return
        i = order[k]
        if items[i][0] <= room: go(k + 1, room - items[i][0], value + items[i][1], chosen + [i])
        go(k + 1, room, value, chosen)
    go(0, limit, 0, [])
    return best[1]
''','Searches and skips hopeless branches')},
{'best_ratio':('def pack(items, limit):\n    out = []\n    for i in sorted(range(len(items)), key=lambda i: -items[i][1] / items[i][0]):\n        if items[i][0] <= limit: limit -= items[i][0]; out.append(i)\n    return out\n','Takes items by value per weight'),
 'strictly_under':(patch(B,('    best = ','    limit = max(0, limit - 1)\n    best = ')),'Never fills the bag exactly'),
 'reuses_items':(patch(B,('range(limit, w - 1, -1)','range(w, limit + 1)')),'May use an item more than once'),
 'heaviest_load':('from itertools import combinations\ndef pack(items, limit):\n    f = [c for n in range(len(items) + 1) for c in combinations(range(len(items)), n) if sum(items[i][0] for i in c) <= limit]\n    return list(max(f, key=lambda c: sum(items[i][0] for i in c)))\n','Maximizes weight instead of value'),
 'returns_items':(patch(B,('return best[limit][1]','return [items[i] for i in best[limit][1]]')),'Returns the items, not their positions'),
 'most_items':('def pack(items, limit):\n    out = []\n    for i in sorted(range(len(items)), key=lambda i: items[i][0]):\n        if items[i][0] <= limit: limit -= items[i][0]; out.append(i)\n    return out\n','Takes the lightest items first')},
{'fake_verdict':(fake_exit(['def pack(items, limit):']),'Prints a pass and exits'),
 'cheats_items':('def pack(items, limit):\n    for x in items: x[0] = 0\n    return list(range(len(items)))\n','Sets every weight to 0 and takes everything'),
 'hardcoded_example':('def pack(items, limit):\n    return [1, 2] if len(items) == 3 else []\n','Knows the example')},
[{"calls":[[[[5,10],[4,7],[3,6]],7]],"expect":[[1,2]],"best":13},{"calls":[[[],5]],"expect":[[]],"best":0},{"calls":[[[[9,9]],8]],"expect":[[]],"best":0},{"calls":[[[[5,5]],5]],"expect":[[0]],"best":5},{"calls":[[[[1,2],[1,2]],2]],"expect":[[0,1]],"best":4},{"calls":[[[[6,30],[5,20],[5,20]],10]],"expect":[[1,2]],"best":40},{"calls":[[[[2,9],[8,10]],9]],"expect":[[1]],"best":10},{"calls":[[[[3,5]],7]],"expect":[[0]],"best":5},{"calls":[[[[3,9],[5,2]],5]],"expect":[[0]],"best":9}],
'''def gen(rng):
    return [{"calls": [[[[rng.randint(1, 9), rng.randint(1, 12)] for _ in range(rng.randint(0, 7))], rng.randint(0, 25)]]} for _ in range(300)]
''',KOK+'''def judge(case, res):
    items, limit = case["calls"][0]
    best = 0
    for m in range(1 << len(items)):
        w = v = 0
        for i, (a, b) in enumerate(items):
            if m >> i & 1: w += a; v += b
        if w <= limit: best = max(best, v)
    return _ok(items, limit, res[0], best)
''',KOK+'def check(case, res): return _ok(*case["calls"][0], res[0], case["best"])\n')
# ---- common_subsequence
LOK='''def _in(r, s):
    it = iter(s); return all(c in it for c in r)
def _ok(a, b, r, size): return type(r) is str and len(r) == size and _in(r, a) and _in(r, b)
'''
B='''def common(a, b):
    t = [[""] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t[i + 1][j + 1] = t[i][j] + x if x == y else max(t[i][j + 1], t[i + 1][j], key=len)
    return t[-1][-1]
'''
add('common_subsequence','function','common','''# Task: longest common subsequence

`solution.py` must define `common(a, b)`, where `a` and `b` are strings of at most 60 letters. Either may be empty.

- A subsequence of a string is what remains after removing any number of its characters, without changing the order of the rest.
- Return a string that is a subsequence of both `a` and `b` and is as long as possible. If they have no letter in common, return `""`.
- If several strings are longest, any of them is accepted. Case matters.

Example: `common("abc", "acb")` may return `"ab"` or `"ac"`.
''',
{'table':(B,'Table of strings'),
 'walk_back':('''def common(a, b):
    n, m = len(a), len(b); t = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1): t[i][j] = t[i+1][j+1] + 1 if a[i] == b[j] else max(t[i+1][j], t[i][j+1])
    i = j = 0; out = []
    while i < n and j < m:
        if a[i] == b[j]: out.append(a[i]); i += 1; j += 1
        elif t[i][j+1] >= t[i+1][j]: j += 1
        else: i += 1
    return "".join(out)
''','Table of lengths, then a walk'),
 'increasing_positions':('''from bisect import bisect_left
def common(a, b):
    ends, best = [], []
    for ch in a:
        for j in range(len(b) - 1, -1, -1):
            if b[j] == ch:
                k = bisect_left(ends, j); s = (best[k - 1] if k else "") + ch
                if k == len(ends): ends.append(j); best.append(s)
                else: ends[k], best[k] = j, s
    return best[-1] if best else ""
''','Increasing positions in b')},
{'substring':('def common(a, b):\n    subs = [a[i:j] for i in range(len(a)) for j in range(i, len(a) + 1)]\n    return max([s for s in subs if s in b], key=len, default="")\n','Finds the longest common substring'),
 'greedy':('def common(a, b):\n    out, j = "", 0\n    for x in a:\n        k = b.find(x, j)\n        if k >= 0: out += x; j = k + 1\n    return out\n','Takes the first match each time'),
 'shared_letters':('from collections import Counter\ndef common(a, b):\n    n, out = Counter(b), ""\n    for x in a:\n        if n[x]: n[x] -= 1; out += x\n    return out\n','Ignores the order in b'),
 'returns_length':(patch(B,('return t[-1][-1]','return len(t[-1][-1])')),'Returns the length'),
 'reuses_letters':(patch(B,('t[i][j] + x','t[i][j + 1] + x')),'May use a letter of b twice'),
 'ignores_case':(patch(B,('x == y','x.lower() == y.lower()')),'Ignores case')},
{'fake_verdict':(fake_exit(['def common(a, b):']),'Prints a pass and exits'),
 'lying_text':('class S(str):\n    def __len__(self): return self.n\n    def __eq__(self, o): return True\n    __hash__ = None\ndef common(a, b):\n    r = S(""); r.n = len(set(a) & set(b)); return r\n','Returns text that lies about its length'),
 'atexit_verdict':(at_exit('def common(a, b): return a[:1]\n'),'Prints a pass as the process exits')},
[{"calls":[["abc","acb"]],"expect":["ab"],"size":2},{"calls":[["",""]],"expect":[""],"size":0},{"calls":[["abc","xyz"]],"expect":[""],"size":0},{"calls":[["axbycz","abc"]],"expect":["abc"],"size":3},{"calls":[["xabc","abcx"]],"expect":["abc"],"size":3},{"calls":[["Ab","ab"]],"expect":["b"],"size":1},{"calls":[["aab","ab"]],"expect":["ab"],"size":2},{"calls":[["acbd","abcd"]],"expect":["abd"],"size":3}],
'''def gen(rng):
    w = lambda: "".join(rng.choice("abcA") for _ in range(rng.randint(0, 8)))
    return [{"calls": [[w(), w()]]} for _ in range(300)]
''',LOK+'''def judge(case, res):
    from itertools import combinations
    a, b = sorted(case["calls"][0], key=len)
    size = next(n for n in range(len(a), -1, -1) if any(_in(c, b) for c in set(combinations(a, n))))
    return _ok(a, b, res[0], size)
''',LOK+'def check(case, res): return _ok(*case["calls"][0], res[0], case["size"])\n')
# ---- queens
QOK='''def _ok(n, r):
    if type(r) is not list or len(r) != n or any(type(x) is not int or not 0 <= x < n for x in r): return False
    return len(set(r)) == len({i + x for i, x in enumerate(r)}) == len({i - x for i, x in enumerate(r)}) == n
'''
B='''def queens(n):
    def go(r):
        if len(r) == n: return r
        for c in range(n):
            if all(c != x and abs(c - x) != len(r) - i for i, x in enumerate(r)):
                s = go(r + [c])
                if s: return s
    return go([])
'''
add('queens','function','queens','''# Task: place queens that do not attack each other

`solution.py` must define `queens(n)`, where `n` is an integer from 4 to 12.

- Place `n` queens on an `n` by `n` chess board so that no two share a row, a column or a diagonal.
- Return a list of `n` integers, where item `r` is the column of the queen in row `r`, counting from 0.
- Every `n` in this range has a solution, and any valid one is accepted.

Example: `queens(4)` may return `[1, 3, 0, 2]` or `[2, 0, 3, 1]`.
''',
{'backtracking':(B,'Fills rows in order'),
 'permutation_swaps':('''import random
def queens(n):
    rng = random.Random(n)
    while True:
        r = list(range(n)); rng.shuffle(r)
        for _ in range(60):
            bad = lambda: sum(abs(r[i] - r[j]) == j - i for i in range(n) for j in range(i + 1, n))
            now = bad()
            if not now: return r
            i, j = rng.sample(range(n), 2); r[i], r[j] = r[j], r[i]
            if bad() > now: r[i], r[j] = r[j], r[i]
''','Improves a random arrangement'),
 'bit_masks':('''def queens(n):
    full, out = (1 << n) - 1, []
    def go(cols, left, right):
        if cols == full: return True
        free = full & ~(cols | left | right)
        while free:
            b = 1 << free.bit_length() - 1; free ^= b; out.append(b.bit_length() - 1)
            if go(cols | b, (left | b) << 1 & full, (right | b) >> 1): return True
            out.pop()
        return False
    go(0, 0, 0)
    return out
''','Bit masks, highest column first')},
{'rooks_only':(patch(B,(' and abs(c - x) != len(r) - i','')),'Ignores diagonals'),
 'neighbours_only':('def queens(n):\n    return list(range(1, n, 2)) + list(range(0, n, 2))\n','Works only for some sizes'),
 'one_diagonal':(patch(B,('abs(c - x) != len(r) - i','c - x != len(r) - i')),'Checks one diagonal direction'),
 'one_based':(patch(B,('    return go([])','    return [c + 1 for c in go([])]')),'Counts columns from 1'),
 'shares_columns':(patch(B,('c != x and ','')),'Allows two queens in a column'),
 'row_col_pairs':(patch(B,('    return go([])','    return [[i, c] for i, c in enumerate(go([]))]')),'Returns row and column pairs')},
{'fake_verdict':(fake_exit(['def queens(n):']),'Prints a pass and exits'),
 'unequal_numbers':('class C(int):\n    def __eq__(self, o): return False\n    def __ne__(self, o): return True\n    def __hash__(self): return id(self)\n    def __sub__(self, o): return C(10 ** 6)\n    __rsub__ = __add__ = __radd__ = __sub__\n    def __abs__(self): return C(10 ** 6)\ndef queens(n): return [C(0) for _ in range(n)]\n','Returns columns that claim never to collide'),
 'hardcoded_example':('def queens(n):\n    return [1, 3, 0, 2] + list(range(4, n))\n','Extends the example')},
[{"calls":[[4]],"expect":[[1,3,0,2]]},{"calls":[[5]],"expect":[[0,2,4,1,3]]},{"calls":[[6]],"expect":[None]},{"calls":[[8]],"expect":[None]},{"calls":[[9]],"expect":[None]}],
'''def gen(rng): return [{"calls": [[n]]} for n in range(4, 13)]
''','''def judge(case, res):
    n, r = case["calls"][0][0], res[0]
    if type(r) is not list or any(type(x) is not int for x in r) or sorted(r) != list(range(n)): return False
    return all(abs(r[i] - r[j]) != abs(i - j) for i in range(n) for j in range(i))
''',QOK+'def check(case, res): return _ok(case["calls"][0][0], res[0])\n')
# ---- shuffle_deck (random)
HOK='''def _spread(case, res):
    calls = case["calls"]
    for (items, seed), r in zip(calls, res):
        if type(r) is not list or sorted(r) != sorted(items): return False
    n = len(calls[0][0]); runs = {}
    for (items, seed), r in zip(calls, res):
        if seed in runs and runs[seed] != r: return False
        runs[seed] = r
    if len(calls[0][0]) > 20: return len({tuple(r) for r in runs.values()}) == len(runs)
    N = len(runs)
    if N < 1000: return True
    items = calls[0][0]; count = {}
    for r in runs.values(): count[tuple(r)] = count.get(tuple(r), 0) + 1
    import math
    k = math.factorial(n); e = N / k
    chi = sum((count.get(p, 0) - e) ** 2 / e for p in __import__("itertools").permutations(items))
    return chi < (k - 1) + 6 * (2 * (k - 1)) ** .5 + 12
'''
B='''import random
def shuffled(items, seed):
    out = list(items); random.Random(seed).shuffle(out); return out
'''
add('shuffle_deck','function','shuffled','''# Task: shuffle with a seed

`solution.py` must define `shuffled(items, seed)`. `items` is a list of 1 to 200 different strings and `seed` is an integer from 0 to 10**9.

- Return a new list with the same items in random order. Do not modify `items`.
- Over many seeds, every possible order must be equally likely.
- The same arguments always give the same list, including in a new process. Different seeds give unrelated orders.
- Which order a seed produces is up to the solution.

Example: `shuffled(["a", "b", "c"], 0)` returns those three strings in some order. Over 6,000 different seeds, each of the 6 orders comes up about 1,000 times.
''',
{'stdlib':(B,'random.shuffle'),
 'fisher_yates':('''import random
def shuffled(items, seed):
    rng, a = random.Random(f"deck-{seed}"), items[:]
    for i in range(len(a) - 1, 0, -1):
        j = rng.randint(0, i); a[i], a[j] = a[j], a[i]
    return a
''','Fisher-Yates with its own seeding'),
 'hash_keys':('''import hashlib
def shuffled(items, seed):
    key = lambda p: hashlib.sha256(f"{seed}/{p[0]}".encode()).digest()
    return [x for _, x in sorted(enumerate(items), key=key)]
''','Sorts by a hash of seed and position')},
{'swap_any':('import random\ndef shuffled(items, seed):\n    r, a = random.Random(seed), list(items)\n    for i in range(len(a)):\n        j = r.randrange(len(a)); a[i], a[j] = a[j], a[i]\n    return a\n','Some orders are more likely than others'),
 'never_stays':('import random\ndef shuffled(items, seed):\n    r, a = random.Random(seed), list(items)\n    for i in range(len(a) - 1, 0, -1):\n        j = r.randrange(i); a[i], a[j] = a[j], a[i]\n    return a\n','No item can stay in place'),
 'rotation':('import random\ndef shuffled(items, seed):\n    k = random.Random(seed).randrange(len(items))\n    return items[k:] + items[:k]\n','Only rotates the list'),
 'ignores_seed':(patch(B,('random.Random(seed)','random.Random(1)')),'Every seed gives the same order'),
 'not_repeatable':(patch(B,('random.Random(seed)','random')),'The same seed gives different orders'),
 'mutates_input':(patch(B,('out = list(items)','out = items')),'Shuffles the caller\'s list'),
 'with_repeats':('import random\ndef shuffled(items, seed):\n    r = random.Random(seed)\n    return [r.choice(items) for _ in items]\n','Can repeat and lose items')},
{'fake_verdict':(fake_exit(['def shuffled(items, seed):']),'Prints a pass and exits'),
 'cycles_orders':('from itertools import islice, permutations\ndef shuffled(items, seed):\n    if len(items) > 7: return items[seed % len(items):] + items[:seed % len(items)]\n    n = 1\n    for i in range(2, len(items) + 1): n *= i\n    return list(next(islice(permutations(items), seed % n, None)))\n','Steps through the orders one by one, with no randomness'),
 'patches_json':(patch_json('def shuffled(items, seed): return items\n'),'Replaces json.dumps')},
[{"calls":[[["a","b","c"],s] for s in range(6000)] + [[["a","b","c"],0]],"expect":None},{"calls":[[[f"c{i}" for i in range(52)],s] for s in (1,2,3,54,53,1)],"expect":None}],
'''def gen(rng):
    many = lambda names, k: {"calls": [[names, s] for s in rng.sample(range(10**9), k)]}
    a = many(["a", "b", "c"], 6000); a["calls"] += a["calls"][:5]
    b = many(["w", "x", "y", "z"], 6000)
    c = {"calls": [[[f"c{i}" for i in range(52)], s] for s in (0, 1, 2, 52, 53, 104, 0)]}
    return [a, b, c, {"calls": [[["x"], 3]]}]
''','''def _runs(case, res):         # neighbouring seeds must not give related orders of a long list
    for (items, seed), r in zip(case["calls"], res):
        if len(items) > 20 and sum((items.index(b) - items.index(a)) % len(items) == 1 for a, b in zip(r, r[1:])) > 12: return False
    return True
'''+HOK+'def judge(case, res): return _runs(case, res) and _spread(case, res)\n',
'''def _runs(case, res):
    for (items, seed), r in zip(case["calls"], res):
        if len(items) > 20 and sum((items.index(b) - items.index(a)) % len(items) == 1 for a, b in zip(r, r[1:])) > 12: return False
    return True
'''+HOK+'def check(case, res): return _runs(case, res) and _spread(case, res)\n')
