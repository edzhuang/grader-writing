# Test on the 30 newer tasks, 2026-12-24

INTELLECT-4 and Qwen3.5-9B on the 30 tasks added in 0.2.0, 5 tries each. Scores are `separation`: share of correct solutions passed x share of all others failed.

| | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| Mean score, 30 newer tasks | 0.64 (95% interval 0.54 to 0.74) | 0.05 (0.01 to 0.10) |
| Perfect graders, 30 newer tasks | 86 of 150 | 0 of 150 |
| Graders scoring 0, 30 newer tasks | 51 of 150 | 140 of 150 |
| Mean score, all 50 tasks | 0.66 (0.57 to 0.74) | 0.06 (0.02 to 0.10) |
| Mean score, all 15 held-out tasks | 0.63 (0.48 to 0.78) | 0.04 (0.00 to 0.10) |
| Mean of the best of 5 tries, all 50 tasks | 0.99 | 0.19 |

The rows for 50 and 15 tasks add the scores from `../2026-12-23-first-model-test/`, made with 0.1.1 on the first 20 tasks. Those prompts and labels were not changed since. Intervals are bootstrapped over tasks and tries.

INTELLECT-4 wrote at least one perfect grader for every one of the 30 tasks, which suggests that none is impossible as worded.

With partial credit, 84 of Qwen's 150 tries earn some reward, and its 5 tries differ on 28 of the 30 tasks. Training needs such differences.

Settings are the same as in the first test. Total spend, reruns included: $1.43 (account balance before and after).

## Why graders scored 0

| Cause | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| Runs, but rejects every correct solution | 38 | 45 |
| No valid verdict on most solutions | 6 | 68 |
| Syntax error | 6 | 22 |
| Accepts every bad solution | 0 | 3 |
| Reply cut off before any code | 1 | 2 |

## Changes made during the test

The numbers above are not one untouched run.

1. Three prompts left an input limit unclear, and a correct solution failed on inputs the prompt seemed to allow. They were reworded in 0.2.1, run again for both models, and only the new tries count:

| Task | What was unclear | INTELLECT-4 before | after |
| --- | --- | --- | --- |
| `fill_template` | whether `\r\n` line breaks can occur | 0.47 | 1.00 |
| `free_slots` | whether meetings can end after minute 1440 | 0.73 | 0.36 |
| `sales_report` | how large the numbers can get | 0.33 | 0.80 |

   With 5 tries per task, most of these differences can be chance. The low `free_slots` score after the change comes from bugs in the graders, such as asking for a random number from an empty range. Without the reruns, INTELLECT-4's mean on the 30 tasks was 0.61 and Qwen's 0.04.

2. Four INTELLECT-4 tries failed with a provider error and were run again.

## How the tasks were checked for unfairness

- Every INTELLECT-4 grader that rejected a correct solution was run again with logging. Most showed a bug in the grader; for some the log did not show a cause.
- Every saved grader from both tests was run against a stand-in that compares the task's correct solutions with each other on each input. Apart from the three tasks above, the disagreements that were read came from inputs the prompts rule out. The search does not cover a case where all correct solutions share the same mistake.

All scores come from a second scoring pass. It differed from the first pass on 2 INTELLECT-4 graders, one for `game_of_life` and one for `free_slots`. Repeats showed that both give random verdicts.

## Scores by task

Tasks marked * were reworded.

| Task | INTELLECT-4 | Qwen3.5-9B |
| --- | --- | --- |
| `add_business_days` (held out) | 0.58 | 0.00 |
| `autocomplete` | 0.40 | 0.10 |
| `calc` (held out) | 0.80 | 0.00 |
| `common_subsequence` | 0.80 | 0.00 |
| `compare_lists` (held out) | 0.20 | 0.00 |
| `edit_distance` | 0.80 | 0.00 |
| `fair_split` | 0.60 | 0.00 |
| `fill_template` * | 1.00 | 0.00 |
| `flatten_keys` | 0.40 | 0.00 |
| `free_slots` * | 0.36 | 0.00 |
| `game_of_life` | 0.47 | 0.00 |
| `glob_match` (held out) | 0.58 | 0.00 |
| `gray_code` | 0.78 | 0.51 |
| `interval_set` (held out) | 0.71 | 0.00 |
| `lru_cache` | 0.80 | 0.00 |
| `luhn_check` | 0.80 | 0.00 |
| `pack_bag` (held out) | 0.80 | 0.09 |
| `priority_queue` (held out) | 0.40 | 0.00 |
| `queens` | 0.60 | 0.31 |
| `read_config` | 0.58 | 0.00 |
| `roman_numeral` | 1.00 | 0.00 |
| `run_lengths` | 0.96 | 0.18 |
| `sales_report` * | 0.80 | 0.18 |
| `shuffle_deck` (held out) | 0.36 | 0.12 |
| `spiral_order` (held out) | 0.80 | 0.00 |
| `stock_room` | 0.40 | 0.00 |
| `to_base` | 0.78 | 0.00 |
| `top_words` | 1.00 | 0.00 |
| `two_teams` | 0.58 | 0.00 |
| `window_medians` | 0.20 | 0.00 |

`attempts.jsonl.gz` has every reply, score and verdict. Tries with the old wording are included with `"set": "old wording"`.
