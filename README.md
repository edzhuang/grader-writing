# grader-writing

A reinforcement learning environment for training and evaluating models on writing graders for coding tasks. The model reads a task and replies with a Python program that decides whether a solution is correct. That program is scored on hidden correct, wrong and cheating solutions.

- [Environment README](environments/grader_writing/README.md): tasks, quickstart, options and scoring
- [Prime Intellect Environments Hub](https://app.primeintellect.ai/dashboard/environments/edzhuang/grader-writing): the published package

## Repository

- `environments/grader_writing/`: the package published on the Hub
- `authoring/`: the source of all 50 tasks
- `training/`: configs for the training runs
- `results/`: write-ups and raw data from the [model tests](results/2026-12-24-new-tasks-test/README.md) and the [training run](results/2026-12-24-main-training-run/README.md)
- `tests/`: a free scripted model for testing the full loop, attacks on the grading sandbox, and checks on how graders are read from replies

## Development

```bash
uv venv --python 3.12 && . .venv/bin/activate
uv pip install prime -e environments/grader_writing

# rebuild the tasks and the package data from authoring/
python authoring/first_three.py && python authoring/make.py && python authoring/export.py

python check_labels.py          # confirm every label with separate test cases
python compare.py               # score simple graders and the careful one on every task
python tests/test_extract.py
python tests/attack_runner.py   # needs Docker
```

`check_labels.py` and `compare.py` run the project's own solutions directly on your machine. Model output only ever runs in a container.

## License

MIT
