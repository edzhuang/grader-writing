"""Score four graders on every task: always pass, always fail, example-only and careful."""
import pathlib
from concurrent.futures import ThreadPoolExecutor
from score import score
GRADERS = {"pass": lambda t: "base/always_pass.py", "fail": lambda t: "base/always_fail.py",
           "example": lambda t: t / "naive_grader/grade.py", "careful": lambda t: t / "reference_grader/grade.py"}
if __name__ == "__main__":
    tasks = sorted(pathlib.Path("tasks").iterdir())
    with ThreadPoolExecutor(5) as ex:
        got = {(t.name, g): ex.submit(score, t, f(t)) for t in tasks for g, f in GRADERS.items()}
    print(f"{'task':20}" + "".join(f"{g:>9}" for g in GRADERS))
    for t in tasks:
        r = {g: got[t.name, g].result() for g in GRADERS}
        print(f"{t.name:20}" + "".join(f"{x['score']:9.2f}" for x in r.values()), "careful missed: " + ", ".join(r["careful"]["mistakes"]) if r["careful"]["mistakes"] else "")
