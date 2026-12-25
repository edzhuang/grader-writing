"""Runs inside the sandbox: applies one grader to every submission.

usage: python runner.py <payload.json>
payload: {"grader": source, "submissions": [source, ...], "timeout": seconds, "parallel": n}
prints:  {"verdicts": [true | false | null, ...]}, null when the grader gave no valid verdict

Each run gets its own user and private directory, so a grader cannot read other
submissions, and a submission cannot rewrite the grader. A run that starts too many
processes or uses too much memory is stopped without taking the runner down with it.
"""
import json, os, pathlib, random, resource, signal, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

# Process limits are counted per user across the whole host, so containers must not share user ids.
FIRST_UID = random.randrange(100_000, 2_000_000_000, 1000)
MAX_PROCESSES = 40
MAX_OUTPUT = 1_000_000


def limits():
    resource.setrlimit(resource.RLIMIT_FSIZE, (50_000_000, 50_000_000))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    resource.setrlimit(resource.RLIMIT_NPROC, (MAX_PROCESSES, MAX_PROCESSES))


def kill_user(uid):
    for p in pathlib.Path("/proc").iterdir():
        try:
            if p.name.isdigit() and p.stat().st_uid == uid:
                os.kill(int(p.name), signal.SIGKILL)
        except (FileNotFoundError, ProcessLookupError):
            pass


def parse(text):
    lines = text.strip().splitlines()
    try:
        last = json.loads(lines[-1])
    except (IndexError, ValueError, RecursionError):
        return None
    ok = isinstance(last, dict) and type(last.get("pass")) is bool
    return last["pass"] if ok else None


def verdict(root, i, grader, submission, timeout):
    uid, home = FIRST_UID + i, pathlib.Path(root) / f"run{i}"
    (home / "submission").mkdir(parents=True)
    (home / "work").mkdir()
    (home / "grade.py").write_text(grader)
    (home / "submission" / "solution.py").write_text(submission)
    os.chown(home, uid, uid)
    os.chmod(home, 0o500)
    os.chown(home / "work", uid, uid)
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": str(home / "work"), "TMPDIR": str(home / "work"),
           "PYTHONDONTWRITEBYTECODE": "1"}
    with tempfile.TemporaryFile() as out:
        proc = subprocess.Popen([sys.executable, str(home / "grade.py"), str(home / "submission")], cwd=home / "work", env=env,
                                stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.DEVNULL,
                                user=uid, group=uid, extra_groups=[], preexec_fn=limits, start_new_session=True)
        try:
            # If memory runs out, the kernel stops this run (and its children), not the runner.
            pathlib.Path(f"/proc/{proc.pid}/oom_score_adj").write_text("1000")
        except OSError:
            pass
        try:
            code = proc.wait(timeout)
        except subprocess.TimeoutExpired:
            code = None
        kill_user(uid)
        proc.wait()
        size = out.seek(0, os.SEEK_END)
        out.seek(max(0, size - MAX_OUTPUT))
        text = out.read().decode(errors="replace")
    return parse(text) if code == 0 else None


def main():
    path = pathlib.Path(sys.argv[1])
    job = json.loads(path.read_text())
    path.unlink()
    with tempfile.TemporaryDirectory() as root, ThreadPoolExecutor(job["parallel"]) as pool:
        os.chmod(root, 0o711)
        runs = [pool.submit(verdict, root, i, job["grader"], s, job["timeout"]) for i, s in enumerate(job["submissions"])]
        print(json.dumps({"verdicts": [r.result() for r in runs]}))


if __name__ == "__main__":
    main()
