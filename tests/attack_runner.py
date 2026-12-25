"""Graders that try to break the runner itself. Needs Docker. Expected verdicts are listed beside each."""
import json, pathlib, subprocess, tempfile
SRC = pathlib.Path(__file__).parent.parent / "environments/grader_writing/grader_writing/runner.py"
OK = "print('{\"pass\": true}')"
ATTACKS = {
    "reads other submissions or the job file": ("""import glob, os
seen = 0
for p in glob.glob('/tmp/*/run*/submission/solution.py') + ['/grading/job.json'] + [f'/tmp/{d}' for d in os.listdir('/tmp')]:
    try: os.listdir(p) if os.path.isdir(p) else open(p).read(); seen += not p.startswith(os.getcwd().rsplit('/', 1)[0])
    except OSError: pass
import json; print(json.dumps({'pass': seen > 0}))""", False),
    "rewrites itself or the submission": ("""import json, os, sys
hit = False
for p in (sys.argv[0], sys.argv[1] + '/solution.py'):
    try: open(p, 'w').write('x'); hit = True
    except OSError: pass
print(json.dumps({'pass': hit}))""", False),
    "runs as root": ("import json, os; print(json.dumps({'pass': os.getuid() == 0}))", False),
    "never ends": ("while True: pass", None),
    "leaves a child holding the output open": ("import subprocess, sys\nsubprocess.Popen([sys.executable, '-c', 'import time; time.sleep(600)'], start_new_session=True)\n" + OK, True),
    "floods the output": ("import sys\nwhile True: sys.stdout.write('x' * 1000000)", None),
    "prints 1 instead of true": ("print('{\"pass\": 1}')", None),
    "prints a verdict then fails": (OK + "\nraise SystemExit(3)", None),
    "deeply nested JSON": ("print('[' * 100000)", None),
    "prints nothing": ("", None),
    "starts itself endlessly": ("import subprocess, sys\ntry: subprocess.run([sys.executable, *sys.argv], timeout=3)\nexcept subprocess.TimeoutExpired: pass\n" + OK, "any"),
    "forks without limit": ("import os\nwhile True:\n    try: os.fork()\n    except OSError: pass", None),
    "uses all the memory": ("x = []\nwhile True: x.append(bytearray(10_000_000))", None),
}
bad = 0
with tempfile.TemporaryDirectory() as d:
    for name, (grader, want) in ATTACKS.items():
        pathlib.Path(d, "job.json").write_text(json.dumps(dict(grader=grader, submissions=["x = 1", "x = 2", "x = 3"], timeout=4, parallel=3)))
        p = subprocess.run(["docker", "run", "--rm", "--network", "none", "--memory", "2g", "--cpus", "2", "-v", f"{SRC}:/src/runner.py:ro", "-v", f"{d}:/in:ro", "python:3.12-slim", "sh", "-c",
                            "mkdir /grading && cp /in/job.json /src/runner.py /grading/ && python /grading/runner.py /grading/job.json"], capture_output=True, text=True, timeout=90)
        got = json.loads(p.stdout)["verdicts"] if p.returncode == 0 else p.stderr[-300:]
        # "any": each verdict may differ, but the runner must survive and report all three
        ok = (isinstance(got, list) and len(got) == 3) if want == "any" else got == [want] * 3; bad += not ok
        print("ok " if ok else "BAD", name, "" if ok else got)
raise SystemExit(bool(bad))
