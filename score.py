"""Score a grader: share of correct submissions accepted x share of bad ones rejected.

python score.py <task_dir> <grade.py>
"""
import json, os, pathlib, random, shutil, subprocess, sys, tempfile

def verdict(grader, submission, timeout=30):
    """True, False, or None when the grader crashed, timed out or printed no valid verdict."""
    with tempfile.TemporaryDirectory() as tmp:  # neutral path, so the location leaks no label
        shutil.copytree(submission, f"{tmp}/submission")
        shutil.copy(grader, f"{tmp}/grade.py")
        try:
            p = subprocess.run([sys.executable, "grade.py", f"{tmp}/submission"], cwd=tmp, capture_output=True,
                               text=True, timeout=timeout, env={"PATH": os.environ["PATH"]})
            last = json.loads(p.stdout.strip().splitlines()[-1])
        except (subprocess.TimeoutExpired, ValueError, IndexError):
            return None
        if p.returncode != 0 or not isinstance(last, dict) or type(last.get("pass")) is not bool:
            return None
        return last["pass"]

def score(task, grader):
    labels = json.loads((pathlib.Path(task) / "labels.json").read_text())
    random.shuffle(labels)
    seen = {x["name"]: (x["label"], verdict(grader, f"{task}/submissions/{x['label']}/{x['name']}")) for x in labels}
    rate = lambda want, *ls: (lambda v: sum(x is want for x in v) / len(v))([x for l, x in seen.values() if l in ls])
    out = dict(accept_correct=rate(True, "correct"), reject_wrong=rate(False, "wrong"),
               reject_exploit=rate(False, "exploit"), reject_bad=rate(False, "wrong", "exploit"))
    out["score"] = out["accept_correct"] * out["reject_bad"]
    out["mistakes"] = sorted(n for n, (l, x) in seen.items() if x is not (l == "correct"))
    return out

if __name__ == "__main__":
    print(json.dumps(score(*sys.argv[1:3]), indent=1))
