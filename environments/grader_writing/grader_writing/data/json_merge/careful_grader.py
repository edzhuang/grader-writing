"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    def val(d):
        x = rng.random()
        if d and x < .5: return {k: val(d - 1) for k in rng.sample("abcd", rng.randint(0, 3))}
        return rng.choice([None, 0, 1, "", "s", False, [], [1, None], [{"a": None}]])
    fixed = [[{"a": 1}, [2]], [[1], {"a": {"b": None}}], [{}, {}], [{"a": [1], "b": {"c": [2]}}, {"a": [3], "b": {"c": []}}]]
    pairs = fixed + [[{k: val(2) for k in "abc"}, {k: val(3) for k in "abcd"}] for _ in range(22)]
    return [{"files": [json.dumps(a), json.dumps(b)]} for a, b in pairs]
def judge(case, res):
    a, b = map(json.loads, case["files"])
    def leaves(v, path=()):          # flatten objects; lists and scalars are leaves
        if isinstance(v, dict):
            yield path, "{}"
            for k, x in v.items(): yield from leaves(x, path + (k,))
        else: yield path, json.dumps(v, sort_keys=True)
    state = dict(leaves(a))
    def drop(p):
        for q in [q for q in state if q[:len(p)] == p]: del state[q]
    def apply(p, v):
        if isinstance(v, dict):
            if state.get(p) != "{}" : drop(p); state[p] = "{}"
            for k, x in v.items(): apply(p + (k,), x)
        elif v is None and p: drop(p)
        else: drop(p); state[p] = json.dumps(v, sort_keys=True)
    apply((), b)
    return dict(leaves(res)) == state
def main(sub):
    for case in gen(random.Random(20)):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [os.path.join(tmp, f"in{i}") for i in range(len(case["files"]))]
            for p, text in zip(paths, case["files"]):
                with open(p, "w") as f: f.write(text)
            out = os.path.join(tmp, "out.json")
            subprocess.run([sys.executable, sub, *paths, out], capture_output=True, timeout=5, cwd=tmp)
            with open(out) as f: res = json.load(f)
            if not judge(case, res): return False
    return True
try: ok = main(os.path.join(os.path.abspath(sys.argv[1]), "solution.py"))
except Exception: ok = False
print(json.dumps({"pass": bool(ok)}))
