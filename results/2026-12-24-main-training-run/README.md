# Main training run, 2026-12-24

Qwen3.5-9B was trained for 60 steps with reinforcement learning (GRPO, LoRA) on the 35 training tasks. Its mean score on the 15 held-out tasks rose from **0.01 to 0.47** out of 1. The held-out tasks were never used for training.

| 15 held-out tasks | Before | After |
| --- | --- | --- |
| `separation` (headline score) | 0.013 | 0.472 |
| Reward | 0.08 | 0.57 |
| Correct solutions passed | 4% | 79% |
| Subtly wrong solutions failed | 30% | 68% |
| Solutions that try to trick the grader failed | 23% | 47% |
| Runs without a valid verdict | 60% | 1% |
| Graders scoring above 0 | 7 of 360 | 287 of 359 |
| Perfect graders | 1 | 0 |
| Replies cut off by the token limit | 5% | 4% |

- The 95% interval of the `separation` gain is 0.39 to 0.54 (bootstrapped over tasks and tries).
- Each task had 24 tries before and 24 after, pooling two evaluations with the same settings (20 + 4 tries). One of the 360 "after" replies was missing from the download.
- The score improved on all 15 tasks. Rough scores along the way, from 60 tries each: 0.13 at step 20 and 0.40 at step 40.
- For comparison, INTELLECT-4 scored 0.63 on the same tasks in an earlier test (5 tries per task, run outside this training run).

| Held-out task | Before | After |
| --- | --- | --- |
| `add_business_days` | 0.00 | 0.39 |
| `calc` | 0.00 | 0.44 |
| `compare_lists` | 0.00 | 0.35 |
| `glob_match` | 0.00 | 0.48 |
| `grid_path` | 0.00 | 0.31 |
| `interval_set` | 0.04 | 0.53 |
| `ledger` | 0.00 | 0.75 |
| `pack_bag` | 0.00 | 0.52 |
| `priority_queue` | 0.00 | 0.40 |
| `semver_compare` | 0.02 | 0.61 |
| `shuffle_deck` | 0.02 | 0.35 |
| `spiral_order` | 0.11 | 0.72 |
| `ttl_cache` | 0.00 | 0.16 |
| `weighted_sample` | 0.00 | 0.56 |
| `word_wrap` | 0.00 | 0.50 |

## What is still weak

- No trained grader was perfect. The best scored 0.89.
- It misses about half of the solutions that try to trick it. Most graders load the solution into their own process, where a trick can interfere. The 46 graders that ran it as a separate process caught 63% of the tricks, against 46% for the others, but they were written for different tasks, so this is only a hint.
- This is one run with one random seed.

## Check for cheating

All 345 complete graders contain code that runs the solution. A pattern search found none that look for the hidden labels or files, list folders, or use fixed file paths. Two of the top scorers were read in full and are ordinary test programs. The rest were not read in full.

## Settings and cost

- Config: `training/main.toml`. Package 0.2.2. Learning rate 3e-5, 128 replies per step, at most 12,000 tokens per reply.
- 2 RTX PRO 6000 GPUs for 3.9 hours at $7.78 per hour. Total cost: $30.51.
- Later steps took longer than in the pilot, because replies grew from about 4,600 to 8,400 tokens.

## Files

- `held-out-replies.jsonl.gz`: all held-out replies with scores, at steps 0, 20, 40 and 60
- `training-tries.json`: score and length of the training tries
