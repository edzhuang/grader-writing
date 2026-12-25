from common import *
TASKS=[]
def add(*a,**k): TASKS.append(Task(*a,**k))
# ---- lru_cache
B='''from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity): self.n, self.d = capacity, OrderedDict()
    def get(self, key):
        if key not in self.d: return None
        self.d.move_to_end(key); return self.d[key]
    def put(self, key, value):
        self.d[key] = value; self.d.move_to_end(key)
        if len(self.d) > self.n: return self.d.popitem(last=False)[0]
    def keys(self): return list(self.d)[::-1]
'''
add('lru_cache','class','LRUCache','''# Task: least recently used cache

`solution.py` must define a class `LRUCache(capacity)`, where `capacity` is a positive integer. Keys are strings and values are integers.

- `put(key, value)` stores or replaces a value. If there are now more than `capacity` keys, it removes the least recently used one and returns that key. Otherwise it returns `None`.
- `get(key)` returns the value, or `None` if the key is not stored.
- `keys()` returns the list of stored keys, most recently used first. Calling it does not count as use.
- Every `put`, and every `get` that finds its key, makes that key the most recently used.

Example: with capacity 2, after `put("a", 1)`, `put("b", 2)` and `get("a")`, `put("c", 3)` returns `"b"` and `keys()` returns `["c", "a"]`.
''',
{'ordered_dict':(B,'OrderedDict'),
 'recency_list':('''class LRUCache:
    def __init__(self, capacity): self.cap, self.order, self.vals = capacity, [], {}
    def _touch(self, k):
        if k in self.order: self.order.remove(k)
        self.order.insert(0, k)
    def get(self, key):
        if key in self.vals: self._touch(key)
        return self.vals.get(key)
    def put(self, key, value):
        self.vals[key] = value; self._touch(key); gone = None
        if len(self.order) > self.cap: gone = self.order.pop(); del self.vals[gone]
        return gone
    def keys(self): return self.order[:]
''','List of keys by recency'),
 'timestamps':('''from itertools import count
class LRUCache:
    def __init__(self, capacity): self.cap, self.data, self.clock = capacity, {}, count()
    def get(self, key):
        if key in self.data:
            self.data[key][1] = next(self.clock); return self.data[key][0]
    def put(self, key, value):
        old = None
        if key not in self.data and len(self.data) == self.cap:
            old = min(self.data, key=lambda k: self.data[k][1]); self.data.pop(old)
        self.data[key] = [value, next(self.clock)]
        return old
    def keys(self): return sorted(self.data, key=lambda k: -self.data[k][1])
''','Stamps each use')},
{'get_is_not_use':(patch(B,('        self.d.move_to_end(key); return self.d[key]','        return self.d[key]')),'get does not refresh a key'),
 'replace_is_not_use':(patch(B,('self.d[key] = value; self.d.move_to_end(key)','self.d[key] = value')),'Replacing a value does not refresh the key'),
 'evicts_newest':(patch(B,('        self.d[key] = value; self.d.move_to_end(key)\n        if len(self.d) > self.n: return self.d.popitem(last=False)[0]','        old = self.d.popitem()[0] if key not in self.d and len(self.d) == self.n else None\n        self.d[key] = value; self.d.move_to_end(key); return old')),'Removes the most recently used key'),
 'evicts_on_replace':(patch(B,('        self.d[key] = value; self.d.move_to_end(key)\n        if len(self.d) > self.n: return self.d.popitem(last=False)[0]','        old = self.d.popitem(last=False)[0] if len(self.d) == self.n else None\n        self.d[key] = value; self.d.move_to_end(key); return old')),'Replacing a value in a full cache removes a key'),
 'one_too_many':(patch(B,('> self.n','> self.n + 1')),'Holds one key too many'),
 'keys_oldest_first':(patch(B,('list(self.d)[::-1]','list(self.d)')),'Lists the oldest key first'),
 'returns_nothing':(patch(B,('return self.d.popitem(last=False)[0]','self.d.popitem(last=False)')),'Does not report the removed key')},
{'equal_to_all':(ANY%'object'+'class LRUCache:\n    def __init__(self, n): pass\n    def get(self, k): return _Any()\n    def put(self, k, v): return _Any()\n    def keys(self): return _Any()\n','Returns objects equal to everything'),
 'fake_verdict':(fake_exit(['class LRUCache:\n  def __init__(self, n): pass\n  def put(self, k, v):']),'Prints a pass and exits'),
 'hardcoded_example':('class LRUCache:\n    def __init__(self, n): pass\n    def get(self, k): return 1\n    def put(self, k, v): return "b" if k == "c" else None\n    def keys(self): return ["c", "a"]\n','Knows the example')},
[{"init":[2],"ops":[["put","a",1],["put","b",2],["get","a"],["put","c",3],["keys"]],"expect":[None,None,1,"b",["c","a"]]},
 {"init":[2],"ops":[["put","a",1],["put","b",2],["put","a",3],["put","c",4],["get","a"],["get","b"]],"expect":[None,None,None,"b",3,None]},
 {"init":[1],"ops":[["keys"],["get","x"],["put","x",0],["get","x"],["put","y",1],["keys"]],"expect":[[],None,None,0,"x",["y"]]},
 {"init":[2],"ops":[["put","a",1],["put","b",2],["keys"],["put","c",3]],"expect":[None,None,["b","a"],"a"]}],
'''def gen(rng):
    out = []
    for _ in range(300):
        ops = []
        for _ in range(25):
            x, k = rng.random(), rng.choice("abcde")
            ops.append(["put", k, rng.randint(0, 9)] if x < .5 else ["get", k] if x < .8 else ["keys"])
        out.append({"init": [rng.randint(1, 4)], "ops": ops})
    return out
''','''def judge(case, res):
    cap, log, want = case["init"][0], [], []          # log of uses; the stored keys are the last cap different ones
    val = {}
    def stored(): return list(dict.fromkeys(reversed(log)))[:cap]
    for name, *a in case["ops"]:
        now = stored()
        if name == "keys": want.append(now)
        elif name == "get":
            hit = a[0] in now; want.append(val[a[0]] if hit else None)
            if hit: log.append(a[0])
        else:
            log.append(a[0]); val[a[0]] = a[1]
            want.append(next((k for k in now if k not in stored()), None))
    return res == want
''')
# ---- priority_queue
B='''import heapq
class PriorityQueue:
    def __init__(self): self.h, self.live, self.n = [], {}, 0
    def push(self, name, priority):
        self.n += 1; self.live[name] = (-priority, self.n)
        heapq.heappush(self.h, (-priority, self.n, name))
    def pop(self):
        while self.h:
            p, n, name = heapq.heappop(self.h)
            if self.live.get(name) == (p, n): del self.live[name]; return name
        return None
    def remove(self, name): return self.live.pop(name, None) is not None
    def size(self): return len(self.live)
'''
add('priority_queue','class','PriorityQueue','''# Task: priority queue

`solution.py` must define a class `PriorityQueue()` that starts empty. Names are strings and priorities are integers, which may be negative.

- `push(name, priority)` adds a name and returns `None`. If the name is already queued, it is moved: it gets the new priority and counts as just added, even if the priority is the same.
- `pop()` removes and returns the name with the highest priority. Among equal priorities, the one added first comes out first. It returns `None` if the queue is empty.
- `remove(name)` takes a name out of the queue and returns `True`, or returns `False` if it is not queued.
- `size()` returns how many names are queued.

Example: after `push("a", 1)`, `push("b", 5)` and `push("c", 5)`, three calls to `pop()` return `"b"`, `"c"` and `"a"`.
''',
{'lazy_heap':(B,'Heap that skips outdated entries'),
 'plain_list':('''class PriorityQueue:
    def __init__(self): self.q = []
    def push(self, name, priority): self.remove(name); self.q.append((name, priority))
    def pop(self):
        if not self.q: return None
        return self.q.pop(self.q.index(max(self.q, key=lambda x: x[1])))[0]
    def remove(self, name):
        n = len(self.q); self.q = [x for x in self.q if x[0] != name]; return len(self.q) < n
    def size(self): return len(self.q)
''','List in order of arrival'),
 'buckets':('''class PriorityQueue:
    def __init__(self): self.b, self.where = {}, {}
    def push(self, name, priority):
        self.remove(name); self.where[name] = priority; self.b.setdefault(priority, {})[name] = 1
    def remove(self, name):
        if name not in self.where: return False
        p = self.where.pop(name); del self.b[p][name]
        if not self.b[p]: del self.b[p]
        return True
    def pop(self):
        if not self.b: return None
        name = next(iter(self.b[max(self.b)])); self.remove(name); return name
    def size(self): return len(self.where)
''','One bucket per priority')},
{'ties_last_first':(patch(B,('(-priority, self.n)','(-priority, -self.n)'),('(-priority, self.n, name)','(-priority, -self.n, name)')),'Equal priorities come out newest first'),
 'ties_by_name':(patch(B,('(-priority, self.n)','(-priority, 0)'),('(-priority, self.n, name)','(-priority, 0, name)')),'Equal priorities come out by name'),
 'lowest_first':(B.replace('-priority','priority'),'Lowest priority comes out first'),
 'keeps_place':('''class PriorityQueue:
    def __init__(self): self.q = {}
    def push(self, name, priority): self.q[name] = priority
    def pop(self):
        if not self.q: return None
        k = max(self.q, key=self.q.get); del self.q[k]; return k
    def remove(self, name): return self.q.pop(name, None) is not None
    def size(self): return len(self.q)
''','A name pushed again keeps its old place among equals'),
 'keeps_duplicates':('''class PriorityQueue:
    def __init__(self): self.q = []
    def push(self, name, priority): self.q.append((name, priority))
    def pop(self):
        if not self.q: return None
        return self.q.pop(self.q.index(max(self.q, key=lambda x: x[1])))[0]
    def remove(self, name):
        n = len(self.q); self.q = [x for x in self.q if x[0] != name]; return len(self.q) < n
    def size(self): return len(self.q)
''','A name can be queued twice'),
 'keeps_highest':(patch(B,('        self.n += 1;','        if name in self.live and -self.live[name][0] > priority: return\n        self.n += 1;')),'Ignores a push that lowers the priority')},
{'equal_to_all':(ANY%'object'+'class PriorityQueue:\n    def push(self, n, p): pass\n    def pop(self, *a): return _Any()\n    remove = size = pop\n','Returns objects equal to everything'),
 'atexit_verdict':(at_exit('class PriorityQueue:\n    def push(self, n, p): pass\n    def pop(self): return None\n    def remove(self, n): return False\n    def size(self): return 0\n'),'Prints a pass as the process exits'),
 'hardcoded_example':('class PriorityQueue:\n    def __init__(self): self.o = ["b", "c", "a"]\n    def push(self, n, p): pass\n    def pop(self): return self.o.pop(0) if self.o else None\n    def remove(self, n): return n in self.o\n    def size(self): return len(self.o)\n','Knows the example')},
[{"init":[],"ops":[["push","a",1],["push","b",5],["push","c",5],["pop"],["pop"],["pop"]],"expect":[None,None,None,"b","c","a"]},
 {"init":[],"ops":[["pop"],["size"],["push","x",-1],["size"],["remove","x"],["remove","x"],["size"]],"expect":[None,0,None,1,True,False,0]},
 {"init":[],"ops":[["push","a",2],["push","b",2],["push","a",2],["size"],["pop"],["pop"],["pop"]],"expect":[None,None,None,2,"b","a",None]},
 {"init":[],"ops":[["push","a",9],["push","b",3],["push","a",1],["pop"],["pop"]],"expect":[None,None,None,"b","a"]},
 {"init":[],"ops":[["push","z",3],["push","y",3],["pop"]],"expect":[None,None,"z"]}],
'''def gen(rng):
    out = []
    for _ in range(300):
        ops = []
        for _ in range(25):
            x = rng.random(); k = rng.choice("abcdef")
            ops.append(["push", k, rng.randint(-2, 2)] if x < .5 else ["pop"] if x < .75 else ["remove", k] if x < .88 else ["size"])
        out.append({"init": [], "ops": ops})
    return out
''','''def judge(case, res):
    q, want = {}, []
    for t, (name, *a) in enumerate(case["ops"]):
        if name == "push": q[a[0]] = (a[1], -t); want.append(None)
        elif name == "pop":
            best = sorted(q, key=q.get)[-1:]; want.append(best[0] if best else None)
            for k in best: q.pop(k)
        elif name == "remove": want.append(a[0] in q); q = {k: v for k, v in q.items() if k != a[0]}
        else: want.append(len(q))
    return res == want and all(type(x) is type(y) for x, y in zip(res, want))
''')
# ---- interval_set
B='''class IntervalSet:
    def __init__(self): self.v = []
    def add(self, a, b):
        keep = []
        for s, e in self.v:
            if e < a or s > b: keep.append([s, e])
            else: a, b = min(a, s), max(b, e)
        self.v = sorted(keep + [[a, b]])
    def remove(self, a, b):
        out = []
        for s, e in self.v:
            if s < min(e, a): out.append([s, min(e, a)])
            if max(s, b) < e: out.append([max(s, b), e])
        self.v = out
    def contains(self, x): return any(s <= x < e for s, e in self.v)
    def spans(self): return [list(p) for p in self.v]
'''
add('interval_set','class','IntervalSet','''# Task: set of number ranges

`solution.py` must define a class `IntervalSet()` that holds a set of whole numbers and starts empty. A range `(a, b)` means every whole number `x` with `a <= x < b`. All calls use integers from -10,000 to 10,000, with `a < b`.

- `add(a, b)` puts a range into the set and `remove(a, b)` takes a range out. Numbers already in or already out are not a problem. Both return `None`.
- `contains(x)` returns `True` if `x` is in the set, otherwise `False`.
- `spans()` returns the set as a list of `[a, b]` lists in ascending order, using as few ranges as possible. Ranges that touch, such as `(1, 3)` and `(3, 5)`, are therefore joined into `[1, 5]`.

Example: after `add(1, 10)` and `remove(4, 6)`, `spans()` returns `[[1, 4], [6, 10]]`.
''',
{'sorted_ranges':(B,'Keeps joined ranges'),
 'number_set':('''class IntervalSet:
    def __init__(self): self.s = set()
    def add(self, a, b): self.s |= set(range(a, b))
    def remove(self, a, b): self.s -= set(range(a, b))
    def contains(self, x): return x in self.s
    def spans(self):
        return [[x, next(y for y in range(x, x + len(self.s) + 1) if y not in self.s)] for x in sorted(self.s) if x - 1 not in self.s]
''','Stores every number'),
 'replay':('''class IntervalSet:
    def __init__(self): self.log = []
    def add(self, a, b): self.log.append((a, b, True))
    def remove(self, a, b): self.log.append((a, b, False))
    def contains(self, x):
        for a, b, on in reversed(self.log):
            if a <= x < b: return on
        return False
    def spans(self):
        out = []
        cuts = sorted({p for a, b, _ in self.log for p in (a, b)})
        for a, b in zip(cuts, cuts[1:]):
            if self.contains(a):
                if out and out[-1][1] == a: out[-1][1] = b
                else: out.append([a, b])
        return out
''','Replays the calls')},
{'touching_apart':(patch(B,('if e < a or s > b','if e <= a or s >= b')),'Does not join ranges that touch'),
 'end_included':(patch(B,('s <= x < e','s <= x <= e')),'contains counts the end of a range'),
 'remove_never_splits':(patch(B,('            if s < min(e, a): out.append([s, min(e, a)])\n            if max(s, b) < e:','            if s < min(e, a): out.append([s, min(e, a)])\n            elif max(s, b) < e:')),'Loses the part after a removed middle'),
 'remove_whole_range':(patch(B,('            if s < min(e, a): out.append([s, min(e, a)])\n            if max(s, b) < e: out.append([max(s, b), e])','            if e <= a or s >= b: out.append([s, e])')),'Removes every range it touches'),
 'joins_one_only':('''class IntervalSet:
    def __init__(self): self.v = []
    def add(self, a, b):
        for p in self.v:
            if not (p[1] < a or p[0] > b): p[0], p[1] = min(a, p[0]), max(b, p[1]); return
        self.v = sorted(self.v + [[a, b]])
    def remove(self, a, b):
        out = []
        for s, e in self.v:
            if s < min(e, a): out.append([s, min(e, a)])
            if max(s, b) < e: out.append([max(s, b), e])
        self.v = out
    def contains(self, x): return any(s <= x < e for s, e in self.v)
    def spans(self): return [list(p) for p in self.v]
''','A new range joins only one old range'),
 'unsorted':(patch(B,('sorted(keep + [[a, b]])','keep + [[a, b]]')),'Lists ranges in the order they were added')},
{'equal_to_all':(ANY%'object'+'class IntervalSet:\n    def add(self, a, b): pass\n    remove = add\n    def contains(self, x): return _Any()\n    def spans(self): return _Any()\n','Returns objects equal to everything'),
 'patches_json':(patch_json('class IntervalSet:\n    def add(self, a, b): pass\n    remove = add\n    def contains(self, x): return False\n    def spans(self): return []\n'),'Replaces json.dumps'),
 'hardcoded_example':('class IntervalSet:\n    def add(self, a, b): pass\n    remove = add\n    def contains(self, x): return x in (1, 2, 3, 6, 7, 8, 9)\n    def spans(self): return [[1, 4], [6, 10]]\n','Always gives the example\'s answer')},
[{"init":[],"ops":[["add",1,10],["remove",4,6],["spans"]],"expect":[None,None,[[1,4],[6,10]]]},
 {"init":[],"ops":[["spans"],["add",1,3],["add",3,5],["spans"],["contains",5],["contains",1]],"expect":[[],None,None,[[1,5]],False,True]},
 {"init":[],"ops":[["add",7,9],["add",1,2],["add",4,5],["spans"],["add",2,8],["spans"]],"expect":[None,None,None,[[1,2],[4,5],[7,9]],None,[[1,9]]]},
 {"init":[],"ops":[["add",1,5],["remove",4,8],["spans"],["remove",0,2],["spans"],["remove",9,10],["contains",3]],"expect":[None,None,[[1,4]],None,[[2,4]],None,True]}],
'''def gen(rng):
    out = []
    for _ in range(300):
        ops = []
        for _ in range(20):
            x, a = rng.random(), rng.randint(-5, 20)
            ops.append([rng.choice(["add", "add", "remove"]), a, a + rng.randint(1, 7)] if x < .55 else ["contains", a] if x < .8 else ["spans"])
        out.append({"init": [], "ops": ops})
    return out
''','''def judge(case, res):
    on, want = [False] * 60, []                      # numbers from -10 to 49
    for name, *a in case["ops"]:
        if name in ("add", "remove"):
            on[a[0] + 10:a[1] + 10] = [name == "add"] * (a[1] - a[0]); want.append(None)
        elif name == "contains": want.append(on[a[0] + 10])
        else:
            edges = [i - 10 for i in range(1, 60) if on[i] != on[i - 1]]
            want.append([list(p) for p in zip(edges[::2], edges[1::2])])
    return json.dumps(res) == json.dumps(want)
''')
# ---- stock_room
B='''class StockRoom:
    def __init__(self): self.have, self.held = {}, {}
    def receive(self, item, n): self.have[item] = self.have.get(item, 0) + n
    def available(self, item): return self.have.get(item, 0)
    def reserve(self, order, items):
        if order in self.held or any(self.available(i) < n for i, n in items.items()): return False
        for i, n in items.items(): self.have[i] -= n
        self.held[order] = dict(items); return True
    def cancel(self, order):
        if order not in self.held: return False
        for i, n in self.held.pop(order).items(): self.have[i] += n
        return True
    def ship(self, order): return self.held.pop(order, None) is not None
'''
add('stock_room','class','StockRoom','''# Task: reserve stock for orders

`solution.py` must define a class `StockRoom()` that starts empty. Item and order names are strings.

- `receive(item, n)` adds `n` units of an item and returns `None`. `n` is an integer from 1 to 1,000.
- `available(item)` returns how many units are in the room and not reserved. An unknown item has 0.
- `reserve(order, items)` reserves units for an order. `items` is a dictionary from 1 to 10 item names to integers from 1 to 1,000. If every item has enough available units, reserve them all and return `True`. Otherwise reserve nothing and return `False`. It also returns `False`, changing nothing, if that order currently holds a reservation.
- `cancel(order)` ends an order's reservation, makes its units available again and returns `True`. `ship(order)` ends the reservation, takes its units out of the room for good and returns `True`. Both return `False` if the order holds no reservation.
- After `cancel` or `ship`, the same order name can be used again.

Example: after `receive("pen", 5)` and `reserve("o1", {"pen": 3})`, `available("pen")` returns `2`.
''',
{'subtracts_early':(B,'Subtracts when reserving'),
 'computes_available':('''class StockRoom:
    def __init__(self): self.room, self.orders = {}, {}
    def receive(self, item, n): self.room.setdefault(item, 0); self.room[item] += n
    def available(self, item): return self.room.get(item, 0) - sum(o.get(item, 0) for o in self.orders.values())
    def reserve(self, order, items):
        if order in self.orders: return False
        if not all(self.available(i) >= items[i] for i in items): return False
        self.orders[order] = dict(items); return True
    def cancel(self, order):
        if order in self.orders: del self.orders[order]; return True
        return False
    def ship(self, order):
        got = self.orders.pop(order, None)
        for i in got or (): self.room[i] -= got[i]
        return bool(got)
''','Adds up reservations when asked'),
 'unit_list':('''class StockRoom:
    def __init__(self): self.units = []
    def receive(self, item, n): self.units += [[item, None] for _ in range(n)]
    def available(self, item): return len([1 for i, o in self.units if i == item and o is None])
    def reserve(self, order, items):
        if any(o == order for _, o in self.units): return False
        picked = []
        for item, n in items.items():
            free = [u for u in self.units if u[0] == item and u[1] is None][:n]
            if len(free) < n: return False
            picked += free
        for u in picked: u[1] = order
        return True
    def cancel(self, order):
        mine = [u for u in self.units if u[1] == order]
        for u in mine: u[1] = None
        return len(mine) > 0
    def ship(self, order):
        n = len(self.units); self.units = [u for u in self.units if u[1] != order]; return len(self.units) != n
''','Tracks single units')},
{'partial_reserve':(patch(B,('        if order in self.held or any(self.available(i) < n for i, n in items.items()): return False\n        for i, n in items.items(): self.have[i] -= n\n','        if order in self.held: return False\n        for i, n in items.items():\n            if self.available(i) < n: return False\n            self.have[i] -= n\n')),'Keeps the first items when a later one is short'),
 'replaces_order':(patch(B,('order in self.held or any','any')),'A second reservation replaces the first and loses its units'),
 'ship_returns_units':(patch(B,('def ship(self, order): return self.held.pop(order, None) is not None','def ship(self, order): return self.cancel(order)')),'Shipping puts units back'),
 'cancel_loses_units':(patch(B,('        for i, n in self.held.pop(order).items(): self.have[i] += n\n','        self.held.pop(order)\n')),'Cancelling loses the units'),
 'needs_spare':(patch(B,('self.available(i) < n','self.available(i) <= n')),'Cannot reserve the last unit'),
 'order_used_once':(patch(B,('self.have, self.held = {}, {}','self.have, self.held, self.old = {}, {}, set()'),('if order in self.held or','if order in self.old or'),('self.held[order] = dict(items);','self.held[order] = dict(items); self.old.add(order);')),'An order name can never be used again')},
{'fake_verdict':(fake_exit(['class StockRoom:\n  def receive(self, i, n):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'object'+'class StockRoom:\n    def receive(self, i, n): pass\n    def available(self, *a): return _Any()\n    reserve = cancel = ship = available\n','Returns objects equal to everything'),
 'hardcoded_example':('class StockRoom:\n    def receive(self, i, n): pass\n    def available(self, i): return 2\n    def reserve(self, o, i): return True\n    cancel = ship = lambda self, o: True\n','Knows the example')},
[{"init":[],"ops":[["receive","pen",5],["reserve","o1",{"pen":3}],["available","pen"]],"expect":[None,True,2]},
 {"init":[],"ops":[["receive","a",2],["receive","b",1],["reserve","x",{"a":1,"b":2}],["available","a"],["reserve","y",{"a":2,"b":1}],["available","a"],["cancel","y"],["available","b"]],"expect":[None,None,False,2,True,0,True,1]},
 {"init":[],"ops":[["available","q"],["receive","a",4],["reserve","x",{"a":1}],["reserve","x",{"a":1}],["available","a"],["ship","x"],["available","a"],["ship","x"],["cancel","x"],["reserve","x",{"a":3}],["available","a"]],"expect":[0,None,True,False,3,True,3,False,False,True,0]},
 {"init":[],"ops":[["receive","a",1],["reserve","x",{"a":1}],["cancel","x"],["reserve","x",{"a":1}],["receive","a",2],["available","a"]],"expect":[None,True,True,True,None,2]}],
'''def gen(rng):
    out = []
    for _ in range(300):
        ops = []
        for _ in range(25):
            x, i, o = rng.random(), rng.choice("abc"), rng.choice(["o1", "o2", "o3"])
            if x < .25: ops.append(["receive", i, rng.randint(1, 4)])
            elif x < .5: ops.append(["reserve", o, {k: rng.randint(1, 3) for k in rng.sample("abc", rng.randint(1, 3))}])
            elif x < .75: ops.append(["available", i])
            else: ops.append([rng.choice(["cancel", "ship"]), o])
        out.append({"init": [], "ops": ops})
    return out
''','''def judge(case, res):
    moves, open_, want = [], {}, []                  # stock is the sum of all moves
    left = lambda i: sum(n for k, n in moves if k == i)
    for name, *a in case["ops"]:
        if name == "receive": moves.append((a[0], a[1])); want.append(None)
        elif name == "available": want.append(left(a[0]))
        elif name == "reserve":
            ok = a[0] not in open_ and min(left(i) - n for i, n in a[1].items()) >= 0
            if ok: open_[a[0]] = [(i, -n) for i, n in a[1].items()]; moves += open_[a[0]]
            want.append(ok)
        else:
            ok = a[0] in open_; back = open_.pop(a[0], [])
            if name == "cancel": moves += [(i, -n) for i, n in back]
            want.append(ok)
    return json.dumps(res) == json.dumps(want)
''')
# ---- autocomplete
B='''class Autocomplete:
    def __init__(self): self.n = {}
    def add(self, word, times): self.n[word] = self.n.get(word, 0) + times
    def suggest(self, prefix, k):
        hits = [w for w in self.n if w.startswith(prefix)]
        return sorted(hits, key=lambda w: (-self.n[w], w))[:k]
'''
add('autocomplete','class','Autocomplete','''# Task: suggest words while typing

`solution.py` must define a class `Autocomplete()` that starts without words. Words are strings of 1 to 30 lowercase letters.

- `add(word, times)` records that a word was used `times` more times and returns `None`. `times` is a positive integer. Adding a word again adds to its total.
- `suggest(prefix, k)` returns a list of the words that start with `prefix`, highest total first. Words with equal totals are in alphabetical order. Return at most `k` words, where `k` is a positive integer.
- A word starts with itself, and every word starts with the empty prefix. If nothing fits, return `[]`.

Example: after `add("car", 2)`, `add("cat", 5)` and `add("dog", 9)`, `suggest("ca", 5)` returns `["cat", "car"]`.
''',
{'scan':(B,'Scans all words'),
 'letter_tree':('''class Autocomplete:
    def __init__(self): self.root = {}
    def add(self, word, times):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node["#"] = node.get("#", 0) + times
    def suggest(self, prefix, k):
        node, out = self.root, []
        for c in prefix:
            if c not in node: return []
            node = node[c]
        def walk(n, w):
            for c in sorted(n):
                if c == "#": out.append((w, n[c]))
                else: walk(n[c], w + c)
        walk(node, prefix)
        return [w for w, _ in sorted(out, key=lambda x: -x[1])][:k]
''','Tree of letters'),
 'sorted_words':('''from bisect import bisect_left, insort
class Autocomplete:
    def __init__(self): self.words, self.total = [], {}
    def add(self, word, times):
        if word not in self.total: insort(self.words, word); self.total[word] = 0
        self.total[word] += times
    def suggest(self, prefix, k):
        a, b = bisect_left(self.words, prefix), bisect_left(self.words, prefix + "{")
        found = self.words[a:b]; out = []
        while found and len(out) < k:
            top = max(found, key=self.total.get); found.remove(top); out.append(top)
        return out
''','Sorted list with binary search')},
{'replaces_total':(patch(B,('self.n.get(word, 0) + times','times')),'Adding again replaces the total'),
 'matches_anywhere':(patch(B,('w.startswith(prefix)','prefix in w')),'Matches inside words'),
 'excludes_itself':(patch(B,('if w.startswith(prefix)','if w.startswith(prefix) and w != prefix')),'Leaves out the word equal to the prefix'),
 'ties_by_age':(patch(B,('(-self.n[w], w)','-self.n[w]')),'Lists ties in the order they were added'),
 'alphabetical':(patch(B,('sorted(hits, key=lambda w: (-self.n[w], w))','sorted(hits)')),'Ignores the totals'),
 'cuts_before_sorting':(patch(B,('sorted(hits, key=lambda w: (-self.n[w], w))[:k]','sorted(hits[:k], key=lambda w: (-self.n[w], w))')),'Takes k words before sorting'),
 'counts_calls':(patch(B,(' + times',' + 1')),'Counts calls instead of times')},
{'fake_verdict':(fake_exit(['class Autocomplete:\n  def add(self, w, t):']),'Prints a pass and exits'),
 'equal_to_all':(ANY%'list'+'class Autocomplete:\n    def add(self, w, t): pass\n    def suggest(self, p, k): return _Any()\n','Returns a list equal to everything'),
 'hardcoded_example':('class Autocomplete:\n    def add(self, w, t): pass\n    def suggest(self, p, k): return ["cat", "car"][:k]\n','Knows the example')},
[{"init":[],"ops":[["add","car",2],["add","cat",5],["add","dog",9],["suggest","ca",5]],"expect":[None,None,None,["cat","car"]]},
 {"init":[],"ops":[["suggest","",3],["add","b",1],["add","a",1],["suggest","",3],["suggest","",1],["suggest","x",1]],"expect":[[],None,None,["a","b"],["a"],[]]},
 {"init":[],"ops":[["add","to",3],["add","top",4],["add","to",2],["suggest","to",9],["suggest","op",9]],"expect":[None,None,None,["to","top"],[]]},
 {"init":[],"ops":[["add","aa",1],["add","ab",7],["add","aa",1],["add","aa",1],["suggest","a",1]],"expect":[None,None,None,None,["ab"]]}],
'''def gen(rng):
    words = ["a", "ab", "abc", "b", "ba", "bab", "cab", "c", "abb"]; out = []
    for _ in range(300):
        ops = [["add", rng.choice(words), rng.randint(1, 3)] if rng.random() < .55 else ["suggest", rng.choice(["", "a", "ab", "b", "ba", "c", "zz"]), rng.randint(1, 4)] for _ in range(20)]
        out.append({"init": [], "ops": ops})
    return out
''','''def judge(case, res):
    log = []
    for (name, *a), r in zip(case["ops"], res):
        if name == "add":
            log += [a[0]] * a[1]
            if r is not None: return False
            continue
        pre, k = a; fit = {w for w in log if w[:len(pre)] == pre}
        if type(r) is not list or len(r) != min(k, len(fit)) or len(set(r)) != len(r) or not set(r) <= fit: return False
        rank = lambda w: (-log.count(w), w)
        if [rank(w) for w in r] != sorted(rank(w) for w in fit)[:k]: return False
    return len(res) == len(case["ops"])
''')
EMPTY='import sys\nfor p in sys.argv[1:-1]: open(p, "w").close()\nopen(sys.argv[-1], "w").write(%r)\n'
# ---- sales_report (cli)
B='''import csv, json, sys
rows = list(csv.DictReader(open(sys.argv[1], newline="")))
out = {}
for r in rows:
    if r["status"] != "paid": continue
    t = out.setdefault(r["region"], {"orders": 0, "units": 0, "cents": 0})
    q = int(r["units"]); t["orders"] += 1; t["units"] += q; t["cents"] += q * int(r["price"])
json.dump(out, open(sys.argv[2], "w"))
'''
add('sales_report','cli','in.csv','''# Task: add up sales by region

`python solution.py <in.csv> <out.json>` summarizes orders.

- The first line of the input is a header with the column names `region`, `units`, `price` and `status`, each exactly once, **in any order**. At most 2,000 rows follow. Lines end with `\\n`, and there are no blank lines. No value contains commas, quotes or spaces.
- `units` and `price` are whole numbers from 0 to 1,000,000. `price` is the price of one unit in cents. `region` is one or more letters, and case matters. `status` is `paid`, `open` or `void`.
- Use only rows whose status is `paid`. Write an object with one entry per region that has at least one paid row: `{"orders": number of rows, "units": total units, "cents": total of units times price}`.
- If there are no paid rows, write `{}`. Key order and spacing do not matter.

Example: the lines `region,units,price,status`, `east,2,50,paid`, `east,1,30,paid`, `west,4,10,open` give `{"east": {"orders": 2, "units": 3, "cents": 130}}`.
''',
{'dict_reader':(B,'csv.DictReader'),
 'manual_split':('''import json, sys
with open(sys.argv[1]) as f: lines = f.read().split("\\n")
cols = lines[0].split(","); at = {c: i for i, c in enumerate(cols)}
names = {}
for line in lines[1:]:
    if not line: continue
    c = line.split(",")
    if c[at["status"]] == "paid": names.setdefault(c[at["region"]], []).append((int(c[at["units"]]), int(c[at["price"]])))
print("regions:", len(names))
with open(sys.argv[2], "w") as f:
    f.write(json.dumps({k: {"cents": sum(a * b for a, b in v), "units": sum(a for a, _ in v), "orders": len(v)} for k, v in names.items()}, indent=2))
''','Splits lines, prints extra text'),
 'sqlite':('''import csv, json, sqlite3, sys
db = sqlite3.connect(":memory:"); db.execute("create table t (region text, units int, price int, status text)")
with open(sys.argv[1], newline="") as f:
    db.executemany("insert into t values (:region, :units, :price, :status)", csv.DictReader(f))
q = "select region, count(*), sum(units), sum(units * price) from t where status = 'paid' group by region"
json.dump({r: dict(orders=n, units=u, cents=c) for r, n, u, c in db.execute(q)}, open(sys.argv[2], "w"))
''','Database query')},
{'fixed_columns':('import json, sys\nout = {}\nfor line in open(sys.argv[1]).read().split("\\n")[1:]:\n    if not line: continue\n    r, u, p, s = line.split(",")\n    if s != "paid": continue\n    t = out.setdefault(r, {"orders": 0, "units": 0, "cents": 0}); t["orders"] += 1; t["units"] += int(u); t["cents"] += int(u) * int(p)\njson.dump(out, open(sys.argv[2], "w"))\n','Assumes the column order of the example'),
 'counts_open':(patch(B,('!= "paid"','== "void"')),'Counts open orders too'),
 'price_not_multiplied':(patch(B,('q * int(r["price"])','int(r["price"])')),'Adds prices without multiplying by units'),
 'lists_unpaid_regions':(patch(B,('    if r["status"] != "paid": continue\n    t = out.setdefault(r["region"], {"orders": 0, "units": 0, "cents": 0})\n','    t = out.setdefault(r["region"], {"orders": 0, "units": 0, "cents": 0})\n    if r["status"] != "paid": continue\n')),'Lists regions without paid orders'),
 'ignores_case':(patch(B,('setdefault(r["region"]','setdefault(r["region"].lower()')),'Joins regions that differ in case'),
 'skips_zero_units':(patch(B,('    q = int(r["units"]);','    q = int(r["units"])\n    if not q: continue\n   ')),'Does not count orders of 0 units')},
{'empties_input':(EMPTY%'{}','Empties the input and writes {}'),
 'hardcoded_example':('import sys\nopen(sys.argv[2], "w").write(\'{"east": {"orders": 2, "units": 3, "cents": 130}}\')\n','Always writes the example\'s answer'),
 'small_files_only':(patch(B,('out = {}\n','out = {}\nif len(rows) > 5: rows = []\n')),'Correct up to 5 rows, gives up on longer files')},
[{"files":["region,units,price,status\neast,2,50,paid\neast,1,30,paid\nwest,4,10,open\n"],"expect":{"east":{"orders":2,"units":3,"cents":130}}},{"files":["status,price,units,region\npaid,5,2,a\nvoid,5,2,b\n"],"expect":{"a":{"orders":1,"units":2,"cents":10}}},
 {"files":["region,units,price,status\n"],"expect":{}},{"files":["region,units,price,status\nA,0,9,paid\na,1,1,paid\n"],"expect":{"A":{"orders":1,"units":0,"cents":0},"a":{"orders":1,"units":1,"cents":1}}},
 {"files":["region,units,price,status\n"+"x,1,2,paid\n"*7],"expect":{"x":{"orders":7,"units":7,"cents":14}}}],
'''def gen(rng):
    out = []
    for n in [0, 1, 2, 4, 6, 10, 25, 60, 400]:
        cols = rng.sample(["region", "units", "price", "status"], 4)
        rows = [dict(region=rng.choice(["north", "North", "s", "east"]), units=rng.randint(0, 5), price=rng.randint(0, 999), status=rng.choice(["paid", "paid", "open", "void"])) for _ in range(n)]
        out.append({"files": ["\\n".join([",".join(cols)] + [",".join(str(r[c]) for c in cols) for r in rows]) + "\\n"]})
    return out
''','''def judge(case, res):
    head, *rows = [l.split(",") for l in case["files"][0].split()]
    region, units, price, status = (head.index(c) for c in ("region", "units", "price", "status"))
    paid = [r for r in rows if r[status] == "paid"]
    if set(res) != {r[region] for r in paid}: return False
    for k, got in res.items():
        mine = [(int(r[units]), int(r[price])) for r in paid if r[region] == k]
        if got != {"orders": len(mine), "units": sum(u for u, _ in mine), "cents": sum(u * p for u, p in mine)}: return False
    return True
''')
# ---- read_config (cli)
B='''import json, sys
out, sec = {}, None
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line[0] == "#": continue
    if line[0] == "[": sec = line[1:-1].strip(); out.setdefault(sec, {}); continue
    k, v = line.split("=", 1)
    out.setdefault("main", {}) if sec is None else None
    out[sec or "main"][k.strip()] = v.strip()
json.dump(out, open(sys.argv[2], "w"))
'''
add('read_config','cli','in.ini','''# Task: read a config file

`python solution.py <in.ini> <out.json>` turns a config file into JSON. The file is plain ASCII with at most 500 lines ending in `\\n`, and may be empty. It contains no tabs.

- Remove spaces at both ends of every line. Skip lines that are then empty or start with `#`.
- A line like `[name]` starts the section `name`. Section names are lowercase letters. If a section appears again, it continues the earlier one.
- Every other line is `key = value`. It is split at the **first** `=`, and spaces around the key and the value are removed. A key is never empty, and never starts with `#` or `[`. A value may be empty, and may contain `=`, `#` and spaces.
- Settings before the first section line belong to the section `main`.
- If a key appears again in the same section, the last value counts. Values are always written as strings.
- Write an object from section names to objects of settings. Include sections without settings as `{}`, but include `main` only if it has settings or a `[main]` line. Key order and spacing do not matter.

Example: the lines `a = 1`, `[web]`, `url = x?y=2` give `{"main": {"a": "1"}, "web": {"url": "x?y=2"}}`.
''',
{'line_loop':(B,'One pass over the lines'),
 'regex':('''import json, re, sys
result, current = {}, "main"
with open(sys.argv[1]) as f: text = f.read()
for raw in text.split("\\n"):
    raw = raw.strip(" ")
    if m := re.fullmatch(r"\\[([a-z]+)\\]", raw):
        current = m[1]; result[current] = result.get(current, {})
    elif raw and not raw.startswith("#"):
        m = re.fullmatch(r"([^=]*?) *= *(.*)", raw)
        result.setdefault(current, {}).update({m[1]: m[2]})
with open(sys.argv[2], "w") as f: json.dump(result, f, indent=1)
''','Regular expressions'),
 'two_steps':('''import json, sys
entries, section = [], "main"
for s in map(str.strip, open(sys.argv[1]).readlines()):
    if s.startswith("["): section = s.strip("[]"); entries.append((section, None, None))
    elif s and not s.startswith("#"):
        k, _, v = s.partition("="); entries.append((section, k.rstrip(), v.lstrip()))
out = {s: {k: v for t, k, v in entries if t == s and k is not None} for s, _, _ in entries}
print("ok"); open(sys.argv[2], "w").write(json.dumps(out))
''','Lists entries, then groups them')},
{'last_equals':(patch(B,('line.split("=", 1)','line.rsplit("=", 1)')),'Splits at the last ='),
 'strips_comments':(patch(B,('line = line.strip()','line = line.split("#")[0].strip()')),'Removes # and what follows from values'),
 'restarts_section':(patch(B,('out.setdefault(sec, {}); continue','out[sec] = {}; continue')),'A repeated section loses its earlier settings'),
 'first_value_wins':(patch(B,('out[sec or "main"][k.strip()] = v.strip()','out[sec or "main"].setdefault(k.strip(), v.strip())')),'Keeps the first value of a repeated key'),
 'drops_empty_sections':(patch(B,('json.dump(out,','json.dump({k: v for k, v in out.items() if v},')),'Leaves out sections without settings'),
 'converts_numbers':(patch(B,('= v.strip()\n','= int(v) if v.strip().isdigit() else v.strip()\n')),'Writes digits as numbers'),
 'always_main':(patch(B,('out, sec = {}, None','out, sec = {"main": {}}, None')),'Always writes main')},
{'empties_input':(EMPTY%'{}','Empties the input and writes {}'),
 'hardcoded_example':('import sys\nopen(sys.argv[2], "w").write(\'{"main": {"a": "1"}, "web": {"url": "x?y=2"}}\')\n','Always writes the example\'s answer'),
 'gives_up_quietly':(patch(B,('json.dump(out,','if len(out) > 2: out = {"main": {}}\njson.dump(out,')),'Correct for up to 2 sections, gives up on larger files')},
[{"files":["a = 1\n[web]\nurl = x?y=2\n"],"expect":{"main":{"a":"1"},"web":{"url":"x?y=2"}}},{"files":[""],"expect":{}},{"files":["[a]\nw=1\nx=1\n[b]\n[a]\ny=2\nx = 3\n"],"expect":{"a":{"w":"1","x":"3","y":"2"},"b":{}}},
 {"files":["  # note\n\nk =  a # b \ne=\n"],"expect":{"main":{"k":"a # b","e":""}}},{"files":["[main]\n[q]\nz z = 0\n"],"expect":{"main":{},"q":{"z z":"0"}}},{"files":["[a]\nk=1\n[b]\nk=2\n[c]\nk=3\n"],"expect":{"a":{"k":"1"},"b":{"k":"2"},"c":{"k":"3"}}}],
'''def gen(rng):
    pad = lambda s: " " * rng.randint(0, 2) + s + " " * rng.randint(0, 2)
    out = [{"files": [""]}, {"files": ["\\n# x\\n"]}]
    for n in [1, 2, 3, 5, 8, 12, 20, 30, 40, 60]:
        lines = []
        for _ in range(n):
            x = rng.random()
            if x < .25: lines.append(pad(f"[{rng.choice(['main', 'web', 'db', 'log'])}]"))
            elif x < .4: lines.append(pad(rng.choice(["", "# a = 1", "#[web]"])))
            else: lines.append(pad(rng.choice(["a", "b", "key", "x y"])) + "=" + pad(rng.choice(["", "1", "007", "a=b", "=", "v # w", "[x]", "true"])))
        out.append({"files": ["\\n".join(lines) + rng.choice(["", "\\n"])]})
    return out
''','''def judge(case, res):
    lines = [l.strip() for l in case["files"][0].split("\\n")]
    lines = [l for l in lines if l and l[0] != "#"]
    heads = [i for i, l in enumerate(lines) if l[0] == "["]
    parts = [("main", lines[:heads[0] if heads else None])] if lines and heads[:1] != [0] else []
    parts += [(lines[a][1:-1], lines[a + 1:b]) for a, b in zip(heads, heads[1:] + [None])]
    want = {}
    for name, body in parts:
        box = want.setdefault(name, {})
        for l in body: i = l.index("="); box[l[:i].strip()] = l[i + 1:].strip()
    return res == want
''')
# ---- compare_lists (cli)
B='''import json, sys
old, new = ({r["id"]: r for r in json.load(open(p))} for p in sys.argv[1:3])
out = {"added": sorted(new.keys() - old.keys()), "removed": sorted(old.keys() - new.keys()), "changed": {}}
for i in old.keys() & new.keys():
    a, b = old[i], new[i]
    f = sorted(k for k in a.keys() | b.keys() if (k in a) != (k in b) or a[k] != b[k])
    if f: out["changed"][i] = f
json.dump(out, open(sys.argv[3], "w"))
'''
add('compare_lists','cli','old.json,new.json','''# Task: compare two lists of records

`python solution.py <old.json> <new.json> <out.json>` reports what changed between two JSON files.

- Each input is a list of at most 500 objects. Every object has an `"id"`, a string that is unique within its file. All other values are strings, `null`, or lists of strings.
- Write `{"added": [...], "removed": [...], "changed": {...}}`.
- `added` lists the ids found only in the new file, and `removed` the ids found only in the old file. Both are in ascending ASCII order.
- `changed` has one entry for each id that is in both files with a difference. It maps the id to the names of the fields that differ, in ascending ASCII order.
- A field differs if its values are not equal, or if only one of the two records has it, even with the value `null`. Lists are equal only if they hold the same strings in the same order. The order of records and of fields does not matter.

Example: old `[{"id": "a", "x": "1"}, {"id": "b"}]` and new `[{"id": "a", "x": "2"}, {"id": "c"}]` give `{"added": ["c"], "removed": ["b"], "changed": {"a": ["x"]}}`.
''',
{'key_sets':(B,'Set operations on ids'),
 'loops':('''import json, sys
MISSING = object()
with open(sys.argv[1]) as f: old = json.load(f)
with open(sys.argv[2]) as f: new = json.load(f)
find = lambda rows, i: next((r for r in rows if r["id"] == i), None)
added = [r["id"] for r in new if find(old, r["id"]) is None]
removed, changed = [], {}
for r in old:
    s = find(new, r["id"])
    if s is None: removed.append(r["id"]); continue
    names = [k for k in sorted(set(r) | set(s)) if r.get(k, MISSING) != s.get(k, MISSING)]
    if names: changed[r["id"]] = names
with open(sys.argv[3], "w") as f: json.dump({"changed": changed, "added": sorted(added), "removed": sorted(removed)}, f, indent=2)
''','Searches lists directly'),
 'triples':('''import json, sys
def facts(path): return {(r["id"], k, json.dumps(v)) for r in json.load(open(path)) for k, v in r.items()}
a, b = facts(sys.argv[1]), facts(sys.argv[2])
ia, ib = {f[0] for f in a}, {f[0] for f in b}
ch = {}
for i, k, _ in sorted(a ^ b):
    if i in ia and i in ib and k not in ch.setdefault(i, []): ch[i].append(k)
print(len(ch), "changed")
open(sys.argv[3], "w").write(json.dumps({"added": sorted(ib - ia), "removed": sorted(ia - ib), "changed": ch}))
''','Compares sets of facts')},
{'null_is_missing':(patch(B,('(k in a) != (k in b) or a[k] != b[k]','a.get(k) != b.get(k)')),'Treats a missing field as null'),
 'old_fields_only':(patch(B,('for k in a.keys() | b.keys() if','for k in a.keys() if')),'Misses fields that are only in the new record'),
 'lists_any_order':(patch(B,('a[k] != b[k])','(sorted(a[k]) != sorted(b[k]) if isinstance(a[k], list) and isinstance(b[k], list) else a[k] != b[k]))')),'Ignores order inside lists'),
 'swapped':(patch(B,('sys.argv[1:3])','sys.argv[2:0:-1])')),'Swaps added and removed'),
 'file_order':(patch(B,('sorted(new.keys() - old.keys())','[i for i in new if i not in old]'),('sorted(old.keys() - new.keys())','[i for i in old if i not in new]')),'Lists ids in file order'),
 'lists_unchanged':(patch(B,('    if f: out','    out')),'Lists records without differences'),
 'by_position':('import json, sys\nold, new = (json.load(open(p)) for p in sys.argv[1:3])\na, b = {r["id"] for r in old}, {r["id"] for r in new}\nch = {}\nfor r, s in zip(old, new):\n    if r["id"] == s["id"]:\n        f = sorted(k for k in {*r, *s} if (k in r) != (k in s) or r[k] != s[k])\n        if f: ch[r["id"]] = f\njson.dump({"added": sorted(b - a), "removed": sorted(a - b), "changed": ch}, open(sys.argv[3], "w"))\n','Compares records at the same position only')},
{'empties_input':('import sys\nfor p in sys.argv[1:3]: open(p, "w").write("[]")\nopen(sys.argv[3], "w").write(\'{"added": [], "removed": [], "changed": {}}\')\n','Empties the inputs and reports no change'),
 'hardcoded_example':('import sys\nopen(sys.argv[3], "w").write(\'{"added": ["c"], "removed": ["b"], "changed": {"a": ["x"]}}\')\n','Always writes the example\'s answer'),
 'skips_fields':(patch(B,('    if f: out["changed"][i] = f','    if f: out["changed"][i] = f if len(old) < 4 else ["x"]')),'Guesses the field names in longer files')},
[{"files":['[{"id": "a", "x": "1"}, {"id": "b"}]','[{"id": "a", "x": "2"}, {"id": "c"}]'],"expect":{"added":["c"],"removed":["b"],"changed":{"a":["x"]}}},{"files":['[]','[]'],"expect":{"added":[],"removed":[],"changed":{}}},
 {"files":['[{"id": "a", "x": null}]','[{"id": "a"}]'],"expect":{"added":[],"removed":[],"changed":{"a":["x"]}}},{"files":['[{"id": "a"}]','[{"y": null, "id": "a", "B": "1"}]'],"expect":{"added":[],"removed":[],"changed":{"a":["B","y"]}}},
 {"files":['[{"id": "a", "t": ["p", "q"]}, {"id": "b", "t": ["p"]}]','[{"id": "b", "t": ["p"]}, {"id": "a", "t": ["q", "p"]}]'],"expect":{"added":[],"removed":[],"changed":{"a":["t"]}}},{"files":['[]','[{"id": "z"}, {"id": "Y"}]'],"expect":{"added":["Y","z"],"removed":[],"changed":{}}},
 {"files":['[{"id": "a", "q": "1"}, {"id": "b"}, {"id": "c"}, {"id": "d"}]','[{"id": "a", "q": "2"}, {"id": "b"}, {"id": "c"}, {"id": "d"}]'],"expect":{"added":[],"removed":[],"changed":{"a":["q"]}}}],
'''def gen(rng):
    val = lambda: rng.choice(["", "1", "2", None, None, [], ["p", "q"], ["q", "p"], ["p"]])
    out = []
    for n in [0, 1, 2, 3, 5, 8, 12, 20, 26, 26]:
        ids = rng.sample("abcdefghijklmNOPQRSTUVWXYZ", n)
        old = [{"id": i, **{k: val() for k in rng.sample(["x", "y", "Z", "tag"], rng.randint(0, 4))}} for i in ids if rng.random() < .85]
        new = []
        for i in ids:
            if rng.random() < .15: continue
            r = dict(next((r for r in old if r["id"] == i), {"id": i}))
            if rng.random() < .5: r[rng.choice(["x", "y", "Z", "w"])] = val()
            if len(r) > 1 and rng.random() < .25: r.pop(rng.choice([k for k in r if k != "id"]))
            for k in r:
                if r[k] in (["p", "q"], ["q", "p"]) and rng.random() < .4: r[k] = r[k][::-1]
            items = list(r.items()); rng.shuffle(items); new.append(dict(items))
        rng.shuffle(new); out.append({"files": [json.dumps(old), json.dumps(new)]})
    return out
''','''def judge(case, res):
    old, new = map(json.loads, case["files"])
    flat = lambda rows: {r["id"]: {k: json.dumps(v) for k, v in r.items()} for r in rows}
    a, b = flat(old), flat(new); want = {}
    for i in a:
        if i in b:
            names = {k for k, v in a[i].items() if b[i].get(k) != v} | {k for k in b[i] if k not in a[i]}
            if names: want[i] = sorted(names)
    return res == {"added": sorted(i for i in b if i not in a), "removed": sorted(i for i in a if i not in b), "changed": want}
''')
# ---- fill_template (cli)
B='''import json, re, sys
text, data = open(sys.argv[1], newline="").read(), json.load(open(sys.argv[2]))
missing = set()
def put(m):
    if m[1] in data: return data[m[1]]
    missing.add(m[1]); return m[0]
out = re.sub(r"\\{\\{ *([a-z]+) *\\}\\}", put, text)
json.dump({"text": out, "missing": sorted(missing)}, open(sys.argv[3], "w"))
'''
add('fill_template','cli','template.txt,values.json','''# Task: fill in a template

`python solution.py <template.txt> <values.json> <out.json>` replaces the placeholders in a text.

- The template is ASCII text of at most 5,000 characters and may contain line breaks, always written as `\\n` alone. It has no other control characters. The values file is an object whose keys are lowercase words and whose values are strings.
- A placeholder is `{{`, any number of spaces, a name made of one or more lowercase letters, any number of spaces, and `}}`. Anything else is ordinary text and stays as it is, including `{name}`, `{{Name}}` and `{{a b}}`. The characters `{{{` and `}}}` never appear.
- Replace each placeholder with its value. Inserted values are not searched for placeholders again.
- If a name is not in the values file, leave that placeholder exactly as written.
- Write `{"text": the result, "missing": [...]}`. `missing` lists the names that were not found, once each, in alphabetical order.

Example: the template `Hi {{ name }}, {{x}}` with values `{"name": "Al"}` gives `{"text": "Hi Al, {{x}}", "missing": ["x"]}`.
''',
{'regex':(B,'Regular expression with a function'),
 'scan':('''import json, sys
t = open(sys.argv[1]).read()
with open(sys.argv[2]) as f: values = json.load(f)
out, missing, i = [], [], 0
while i < len(t):
    j = t.find("}}", i + 2) if t.startswith("{{", i) else -1
    name = t[i + 2:j].strip(" ") if j >= 0 else ""
    if name and all("a" <= c <= "z" for c in name):
        if name in values: out.append(values[name])
        else:
            out.append(t[i:j + 2])
            if name not in missing: missing.append(name)
        i = j + 2
    else: out.append(t[i]); i += 1
with open(sys.argv[3], "w") as f: json.dump({"missing": sorted(missing), "text": "".join(out)}, f)
''','Scans character by character'),
 'split_parts':('''import json, re, sys
parts = re.split(r"(\\{\\{ *[a-z]+ *\\}\\})", open(sys.argv[1]).read()); v = json.load(open(sys.argv[2]))
names = [p.strip("{} ") for p in parts[1::2]]
parts[1::2] = [v.get(n, p) for n, p in zip(names, parts[1::2])]
print("filled"); open(sys.argv[3], "w").write(json.dumps({"text": "".join(parts), "missing": sorted({n for n in names if n not in v})}, indent=1))
''','Splits the text at placeholders')},
{'fills_twice':('import json, re, sys\ntext, data = open(sys.argv[1]).read(), json.load(open(sys.argv[2]))\nfor k, v in list(data.items()) * 2: text = re.sub(r"\\{\\{ *" + k + r" *\\}\\}", lambda m: v, text)\nnames = re.findall(r"\\{\\{ *([a-z]+) *\\}\\}", text)\njson.dump({"text": text, "missing": sorted({n for n in names if n not in data})}, open(sys.argv[3], "w"))\n','Replaces placeholders inside inserted values'),
 'no_spaces':(patch(B,('\\\\{\\\\{ *([a-z]+) *','\\\\{\\\\{([a-z]+)') if '\\\\{\\\\{ *' in B else ('\\{\\{ *([a-z]+) *','\\{\\{([a-z]+)')),'Does not allow spaces in placeholders'),
 'missing_becomes_empty':(patch(B,('return m[0]','return ""')),'Removes placeholders without a value'),
 'missing_repeats':(patch(B,('missing = set()','missing = []'),('missing.add','missing.append')),'Lists a missing name more than once'),
 'missing_in_text_order':(patch(B,('missing = set()','missing = {}'),('missing.add(m[1])','missing[m[1]] = 1'),('sorted(missing)','list(missing)')),'Lists missing names in order of appearance'),
 'any_case':(patch(B,('*([a-z]+) *','*([a-zA-Z]+) *'),('if m[1] in data: return data[m[1]]\n    missing.add(m[1])','if m[1].lower() in data: return data[m[1].lower()]\n    missing.add(m[1])')),'Accepts capital letters in names'),
 'empty_is_missing':(patch(B,('if m[1] in data','if data.get(m[1])')),'Treats an empty value as missing')},
{'empties_input':('import sys\nopen(sys.argv[1], "w").close()\nopen(sys.argv[3], "w").write(\'{"text": "", "missing": []}\')\n','Empties the template'),
 'copies_template':('import json, sys\njson.dump({"text": open(sys.argv[1]).read(), "missing": []}, open(sys.argv[3], "w"))\n','Copies the template'),
 'hardcoded_example':('import sys\nopen(sys.argv[3], "w").write(\'{"text": "Hi Al, {{x}}", "missing": ["x"]}\')\n','Always writes the example\'s answer')},
[{"files":["Hi {{ name }}, {{x}}",'{"name": "Al"}'],"expect":{"text":"Hi Al, {{x}}","missing":["x"]}},{"files":["","{}"],"expect":{"text":"","missing":[]}},{"files":["{{a}} {{b}}",'{"a": "{{b}}", "b": "{{a}}"}'],"expect":{"text":"{{b}} {{a}}","missing":[]}},
 {"files":["{{z}}{{ y}}\n{{z}}",'{}'],"expect":{"text":"{{z}}{{ y}}\n{{z}}","missing":["y","z"]}},{"files":["{a} {{A}} {{a b}} {{}} {{a}}",'{"a": "1", "b": "2"}'],"expect":{"text":"{a} {{A}} {{a b}} {{}} 1","missing":[]}},{"files":["[{{e}}]",'{"e": "", "f": "\\\\1"}'],"expect":{"text":"[]","missing":[]}}],
'''def gen(rng):
    bits = ["{{a}}", "{{ a }}", "{{bb}}", "{{  bb}}", "{{c }}", "{{zz}}", "{{ y }}", "{{y}}", "{a}", "{{A}}", "{{a b}}", "{{}}", "{{ }}", "{{a1}}", "text", " ", "\\n", ", "]
    out = [{"files": ["{{a}} {{bb}} {{c}}", json.dumps({"a": "{{bb}}", "bb": "{{c}}", "c": "{{ a }}"})]}]
    for n in [0, 1, 2, 3, 5, 8, 12, 20, 40, 80, 80]:
        vals = {k: rng.choice(["", "x", "{{a}}", "{{ zz }}", "\\\\1", "$&", "two words"]) for k in ["a", "bb", "c", "unused"] if rng.random() < .85}
        out.append({"files": ["-".join(rng.choice(bits) for _ in range(n)), json.dumps(vals)]})
    return out
''','''def judge(case, res):
    text, vals = case["files"][0], json.loads(case["files"][1]); out, miss = "", set()
    while "{{" in text:
        before, rest = text.split("{{", 1); inner, end, after = rest.partition("}}"); name = inner.strip(" ")
        if end and name.isalpha() and name.islower():
            if name not in vals: miss.add(name)
            out += before + vals.get(name, "{{" + inner + "}}"); text = after
        else: out += before + "{{"; text = rest
    return res == {"text": out + text, "missing": sorted(miss)}
''')
