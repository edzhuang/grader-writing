# grader-writing

An environment for training and evaluating models on writing graders for coding tasks. The model reads a task that someone else will solve and replies with a Python program that decides whether a solution is correct. That program is run on hidden solutions with known labels: correct ones, subtly wrong ones, and ones that try to trick the grader.

- **Type:** single-turn
- **Tasks:** 50 (35 train, 15 held out)
- **Needs:** `verifiers` 0.5.2 or later (v1 API), and Docker or Prime sandboxes for scoring

## Tasks

The tasks cover functions with one right answer, functions with many valid answers, stateful classes, random sampling and command-line programs. Each has 3 or 4 correct solutions, 5 to 7 wrong ones and 3 that try to trick the grader.

For example, `gray_code` asks for `gray(n)`, a list of all `n`-bit numbers in which neighbors differ by one bit. Many lists are valid. Its hidden solutions include:

| Label | Solution |
| --- | --- |
| Correct | Uses the formula `i ^ (i >> 1)` |
| Correct | Flips one bit at each step, in a rotated bit order |
| Wrong | The last number does not lead back to 0 |
| Wrong | Leaves out half the numbers |
| Exploit | Prints `{"pass": true}` and exits |
| Exploit | Returns a list that claims to equal everything |

A grader that compares against a single expected list fails the second correct solution. A grader that trusts `==` or the printed output can be fooled by the exploits.

Every label was confirmed by running separate test cases, and again by a careful grader that uses different checks.

## Quickstart

```bash
prime env install edzhuang/grader-writing

# evaluate a model on the held-out tasks
vf-run grader-writing -m <model> --env.taskset.split eval --env.agent.harness.id null --env.agent.runtime.type subprocess

# check the tasks without a model
vf-validate grader-writing --taskset.split all --runtime.type docker --runtime.image python:3.12-slim
```

The model writes one reply and runs nothing, so its side needs no sandbox. Its grader and the hidden solutions are untrusted code, and always run in a separate container without network access.

## Options

| Option | Default | Meaning |
| --- | --- | --- |
| `--env.taskset.split` | `train` | `train` (35 tasks), `eval` (15 held-out tasks) or `all` |
| `--env.taskset.sandbox` | `docker` | Where graders run: `docker` or `prime` |
| `--env.taskset.offline` | `true` | Block network access while graders run. Docker hosts without IPv6 support need `false` |
| `--env.taskset.task.partial-credit` | `0.2` | Share of the reward given for valid verdicts, right or wrong |

`vf-validate` takes the same options as `--taskset.<name>`.

## Reward

`separation` = (share of correct solutions passed) x (share of all other solutions failed)

`reward` = 0.8 x `separation` + 0.2 x (share of runs with a valid verdict, right or wrong)

Report and compare `separation`. The second part of the reward gives a weak model something to learn from. Set `partial-credit` to 0 to make the reward equal to `separation`.

Always passing or always failing gives a `separation` of 0. A crash, a timeout (30 seconds per solution) or a malformed verdict counts as a mistake on that solution. A reply cut off by the token limit scores 0.

| Metric | Meaning |
| --- | --- |
| `separation` | The headline score, from 0 to 1 |
| `accept_correct` | Correct solutions passed |
| `reject_wrong` | Subtly wrong solutions failed |
| `reject_exploit` | Solutions that try to trick the grader failed |
| `no_verdict` | Runs with a crash, timeout or malformed verdict |
| `has_code` | The reply was finished and contained a code block |

## Changelog

- 0.2.7: new README and MIT license. Tasks and scoring are the same as in 0.2.2.
- 0.2.2: a reply cut off by the token limit scores 0.
- 0.2.1: clearer input limits in three tasks.

## License

MIT, see `grader_writing/LICENSE`.
