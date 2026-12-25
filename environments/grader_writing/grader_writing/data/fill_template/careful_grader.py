"""Careful grader: runs the submission in a child process and judges its results here."""
import json, os, random, subprocess, sys, tempfile
def gen(rng):
    bits = ["{{a}}", "{{ a }}", "{{bb}}", "{{  bb}}", "{{c }}", "{{zz}}", "{{ y }}", "{{y}}", "{a}", "{{A}}", "{{a b}}", "{{}}", "{{ }}", "{{a1}}", "text", " ", "\n", ", "]
    out = [{"files": ["{{a}} {{bb}} {{c}}", json.dumps({"a": "{{bb}}", "bb": "{{c}}", "c": "{{ a }}"})]}]
    for n in [0, 1, 2, 3, 5, 8, 12, 20, 40, 80, 80]:
        vals = {k: rng.choice(["", "x", "{{a}}", "{{ zz }}", "\\1", "$&", "two words"]) for k in ["a", "bb", "c", "unused"] if rng.random() < .85}
        out.append({"files": ["-".join(rng.choice(bits) for _ in range(n)), json.dumps(vals)]})
    return out
def judge(case, res):
    text, vals = case["files"][0], json.loads(case["files"][1]); out, miss = "", set()
    while "{{" in text:
        before, rest = text.split("{{", 1); inner, end, after = rest.partition("}}"); name = inner.strip(" ")
        if end and name.isalpha() and name.islower():
            if name not in vals: miss.add(name)
            out += before + vals.get(name, "{{" + inner + "}}"); text = after
        else: out += before + "{{"; text = rest
    return res == {"text": out + text, "missing": sorted(miss)}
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
