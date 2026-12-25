# First model test, 2026-12-23

Two models, all 20 tasks, 5 tries each. Score = share of correct solutions passed x share of all others failed.

| | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| Mean score, all 20 tasks | 0.67 (95% interval 0.54 to 0.80) | 0.07 (0.02 to 0.13) |
| Mean score, 6 held-out tasks | 0.70 (0.43 to 0.93) | 0.07 (0.00 to 0.20) |
| Perfect graders | 57 of 100 | 0 of 100 |
| Graders scoring 0 | 29 of 100 | 89 of 100 |
| Mean of the best of 5 tries | 0.99 | 0.23 |

Intervals are bootstrapped over tasks and tries.

## Settings

- INTELLECT-4: provider defaults (reasoning effort max), at most 65,536 tokens per reply.
- Qwen3.5-9B: thinking on (`reasoning-effort high`; the provider's default is off), at most 40,960 tokens per reply.
- Graders ran in Docker with 2 CPUs and 2 GB of memory. All scores here come from a second scoring pass on a quiet machine, without network access.
- Total spend, pilot and reruns included: $0.94.

## Why graders scored 0

| Cause | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| Runs, but rejects every correct solution | 26 | 27 |
| Crashes, or prints no valid verdict, on most solutions | 2 | 43 |
| Syntax error | 1 | 15 |
| Accepts every bad solution | 0 | 2 |
| Reply cut off before any code | 0 | 2 |

About a dozen of INTELLECT-4's zeros were traced to one bug each, such as a missing import, a wrong expected value or a helper script that cannot find `solution.py`. The rest were not all read.

## Changes made during the test

The numbers above are not one untouched run. The test exposed three faults in the environment, fixed in 0.1.1:

1. A grader that endlessly restarted itself used up the memory and crashed the scoring. It now scores 0. Fixed before the full run.
2. Code blocks opened in the middle of a line were missed. Five INTELLECT-4 replies were rescored from the same text; two `weighted_sample` tries went from 0 to 1.
3. `semver_compare` did not say that numbers have no leading zeros, and one correct solution mishandles them. After the wording fix, this task was run again for both models and only the new tries count. INTELLECT-4's mean went from 0.73 to 0.60, which is within the noise of 5 tries.

One INTELLECT-4 try failed with a provider error and was run again. In the second scoring pass, 199 of 200 scores matched the first; one Qwen grader went from 0.40 to 0 and stayed there in 6 repeats, so the first score was probably an effect of the busy machine.

## Scores by task

| Task | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| `bracket_check` | 0.40 | 0.00 |
| `coin_change` | 0.57 | 0.00 |
| `csv_line` | 0.55 | 0.00 |
| `grid_path` (held out) | 0.98 | 0.00 |
| `json_merge` | 0.78 | 0.00 |
| `ledger` (held out) | 0.87 | 0.00 |
| `log_report` | 0.96 | 0.20 |
| `longest_increasing` | 0.80 | 0.30 |
| `merge_intervals` | 1.00 | 0.00 |
| `normalize_path` | 0.80 | 0.00 |
| `parse_duration` | 1.00 | 0.11 |
| `rank_players` | 0.80 | 0.00 |
| `rate_limiter` | 0.47 | 0.07 |
| `semver_compare` (held out) | 0.60 | 0.00 |
| `split_bill` | 0.40 | 0.00 |
| `task_order` | 0.53 | 0.24 |
| `ttl_cache` (held out) | 0.32 | 0.00 |
| `undo_editor` | 0.20 | 0.00 |
| `weighted_sample` (held out) | 0.44 | 0.27 |
| `word_wrap` (held out) | 1.00 | 0.13 |

`attempts.jsonl.gz` has every reply, score and verdict.
