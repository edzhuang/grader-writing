# Training pilot, 2026-12-24

Two short reinforcement learning runs of Qwen3.5-9B with LoRA on 2 RTX PRO 6000 GPUs ($7.78 per hour together). Total cost: $8.40, almost all of it GPU time. Sandboxes cost well under $0.10.

| | Run 1 | Run 2 |
| --- | --- | --- |
| Config | `training/pilot.toml` | `training/pilot-2.toml` |
| Steps | 5 | 8 |
| Learning rate | 1e-4 | 3e-5 |
| Package | 0.2.1 | 0.2.2 (cut-off replies score 0) |
| Held-out `separation`, before to after | 0.02 to 0.04 | 0.02 to 0.09 |
| Held-out reward, before to after | 0.08 to 0.09 | 0.10 to 0.19 |
| Held-out replies cut off, before to after | 3% to 77% | 3% to 3% |
| Cost | $3.95 | $4.45 |

Held-out scores use 15 tasks with 4 tries each, so they are rough. For run 2, the 95% interval of the `separation` gain is 0.004 to 0.15 (bootstrapped over tasks and tries). In run 2, 11 of 60 graders scored above 0 after training, against 2 of the 59 saved ones before. None of the 11 contains code that looks for the hidden files or labels (keyword search; one was read in full).

## The fault that run 1 exposed

After 5 steps, the model wrote draft after draft until it hit the token limit. A complete earlier draft in such a reply still earned reward. Two changes were made together, so their effects can't be told apart: a cut-off reply now scores 0, and the learning rate is lower. No earlier test result changes, because every cut-off reply in the two model tests had already scored 0.

## Speed

- About 2 minutes to load, then 2.3 minutes per step of 128 replies
- About 3,800 generated tokens per second
- Peak trainer memory: 62 GB of 96 GB

## Files

- `run1-summary.json`, `run2-summary.json`: every reply's task, step, length and scores
- `run1-held-out-replies.jsonl.gz`: full held-out replies of run 1
