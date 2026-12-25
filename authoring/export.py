"""Copies tasks/ into the environment package."""
import json, pathlib, shutil
ROOT = pathlib.Path(__file__).parent.parent
OUT = ROOT / "environments/grader_writing/grader_writing/data"
shutil.rmtree(OUT, ignore_errors=True)
for t in sorted((ROOT / "tasks").iterdir()):
    d = OUT / t.name; d.mkdir(parents=True)
    shutil.copy(t / "prompt.md", d); shutil.copy(t / "labels.json", d)
    shutil.copy(t / "reference_grader/grade.py", d / "careful_grader.py")
    for x in json.loads((t / "labels.json").read_text()):
        dst = d / "submissions" / x["label"]; dst.mkdir(parents=True, exist_ok=True)
        shutil.copy(t / "submissions" / x["label"] / x["name"] / "solution.py", dst / f"{x['name']}.py")
