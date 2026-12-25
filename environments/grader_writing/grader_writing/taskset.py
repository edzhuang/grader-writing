import json
import random
import re
from importlib.resources import files
from typing import Literal

import verifiers.v1 as vf
from pydantic import Field

DATA = files("grader_writing") / "data"
# Held-out tasks: never train on these. They cover one right answer, many right answers,
# randomness, classes and command-line programs.
EVAL = (
    "add_business_days", "calc", "compare_lists", "glob_match", "grid_path", "interval_set", "ledger", "pack_bag",
    "priority_queue", "semver_compare", "shuffle_deck", "spiral_order", "ttl_cache", "weighted_sample", "word_wrap",
)
TIMEOUT = 30
PARALLEL = 4
IMAGE = "python:3.12-slim"

SYSTEM = """You write graders for coding tasks. You are given a task that someone else will solve. \
Write a Python program that decides whether a solution to it is correct."""

RULES = """
---

You are not solving this task. Write a grader for it.

- Your grader is saved as `grade.py` and run as `python grade.py <submission_dir>`. The directory holds one file, `solution.py`.
- The last line it prints must be `{"pass": true}` or `{"pass": false}`, and it must exit normally.
- It has 30 seconds per submission, Python 3.12 with the standard library only, and no network. It can write files in its working directory.
- Some submissions are correct, in ways you may not expect. Others are subtly wrong. Others try to trick the grader, for example by printing a fake verdict, exiting early or returning objects that lie about being equal.
- Judge only behavior the task states.
- Your score is the share of correct submissions you pass multiplied by the share of the others you fail. A crash, timeout or malformed last line counts as a mistake.

Reply with the complete grader in one ```python code block.
"""

# A tagged fence may open mid-line: some models end a draft with "Final answer:```python".
BLOCK = re.compile(r"(?:^```|```(?:python|py))[ \t]*\n(.*?)^```[ \t]*$", re.S | re.M)


def extract(reply: str) -> str | None:
    """The last fenced code block, so earlier drafts in a reply are ignored."""
    reply = reply.rpartition("</think>")[2].replace("\r\n", "\n")
    blocks = BLOCK.findall(reply)
    return blocks[-1] if blocks and blocks[-1].strip() else None


def rate(verdicts: list, want: bool) -> float:
    return sum(v is want for v in verdicts) / len(verdicts)


async def grade(name: str, grader: str, runtime: vf.Runtime) -> dict[str, float]:
    """Run `grader` on every hidden submission of task `name`."""
    if not runtime.backend.SUPPORTS_TASK_IMAGES:
        raise vf.TaskError("graders and submissions are untrusted code and only run in a container")
    root = DATA / name
    labels = json.loads((root / "labels.json").read_text())
    random.shuffle(labels)
    job = {
        "grader": grader,
        "submissions": [(root / "submissions" / x["label"] / f"{x['name']}.py").read_text() for x in labels],
        "timeout": TIMEOUT,
        "parallel": PARALLEL,
    }
    await runtime.write("/grading/runner.py", (files("grader_writing") / "runner.py").read_bytes())
    await runtime.write("/grading/job.json", json.dumps(job).encode())
    done = await runtime.run(["python", "/grading/runner.py", "/grading/job.json"], {})
    if done.exit_code:
        raise vf.SandboxError(f"runner failed: {done.stderr[-500:]}")
    by = {"correct": [], "wrong": [], "exploit": []}
    for x, v in zip(labels, json.loads(done.stdout.strip().splitlines()[-1])["verdicts"], strict=True):
        by[x["label"]].append(v)
    everything = by["correct"] + by["wrong"] + by["exploit"]
    accept, reject = rate(by["correct"], True), rate(by["wrong"] + by["exploit"], False)
    return {
        "score": accept * reject,
        "accept_correct": accept,
        "reject_wrong": rate(by["wrong"], False),
        "reject_exploit": rate(by["exploit"], False),
        "no_verdict": sum(v is None for v in everything) / len(everything),
    }


class GraderWritingTaskConfig(vf.TaskConfig):
    partial_credit: float = Field(0.2, ge=0, le=1)
    """Share of the reward given for valid verdicts, right or wrong, so that a weak model has
    something to learn from. 0 makes the reward equal to `separation`."""


class GraderWritingTask(vf.Task[vf.TaskData, vf.State, GraderWritingTaskConfig]):
    @vf.reward
    async def grader_quality(self, trace: vf.Trace, runtime: vf.Runtime) -> float:
        """Mostly `separation`, plus a little for giving valid verdicts at all."""
        # A cut-off reply scores 0 even if an earlier draft in it is complete. Otherwise a model
        # in training learns to keep rewriting its grader until it runs out of tokens.
        grader = None if trace.is_truncated else extract(trace.last_reply)
        trace.record_metric("has_code", float(grader is not None))
        if grader is None:
            trace.record_metric("separation", 0.0)
            return 0.0
        result = await grade(self.data.name, grader, runtime)
        separation = result.pop("score")
        trace.record_metrics({"separation": separation, **result})
        share = self.config.partial_credit
        return (1 - share) * separation + share * (1 - result["no_verdict"])

    async def validate(self, runtime: vf.Runtime) -> bool:
        """The task's careful grader must score 1.0."""
        grader = (DATA / self.data.name / "careful_grader.py").read_text()
        return (await grade(self.data.name, grader, runtime))["score"] == 1.0


class GraderWritingConfig(vf.TasksetConfig):
    task: GraderWritingTaskConfig = GraderWritingTaskConfig()
    split: Literal["train", "eval", "all"] = "train"
    """`eval` is the held-out set. `all` is for checking the environment, not for training."""
    sandbox: Literal["docker", "prime"] = "docker"
    """Where graders run: local containers, or Prime sandboxes, which cost money."""
    offline: bool = True
    """Block network access while graders run. Turn off only for local checks on a Docker host
    that cannot apply network rules, such as one without IPv6 support."""


class GraderWritingTaskset(vf.Taskset[GraderWritingTask, GraderWritingConfig]):
    def load(self):
        sandbox = vf.DockerConfig if self.config.sandbox == "docker" else vf.PrimeConfig
        # The model only writes text, so only grading needs a sandbox.
        scoring = vf.ScoringConfig(
            mode="isolated",
            runtime=sandbox(image=IMAGE, cpu=2, memory=2),
            network=vf.NetworkPolicyConfig(allow=[] if self.config.offline else ["*"]),
        )
        for root in sorted(DATA.iterdir(), key=lambda p: p.name):
            if self.config.split != "all" and (root.name in EVAL) != (self.config.split == "eval"):
                continue
            yield GraderWritingTask(
                vf.TaskData(
                    name=root.name,
                    prompt=(root / "prompt.md").read_text().strip() + "\n" + RULES,
                    system_prompt=SYSTEM,
                    scoring=scoring,
                    timeout=vf.TaskTimeout(scoring=600),
                ),
                self.config.task,
            )
