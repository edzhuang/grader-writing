# Task: summarize an access log

`python solution.py <log_file> <out_file>` reads a log and writes a JSON list.

- A valid line has exactly five fields separated by single spaces: timestamp, method, path, status, milliseconds. No field is empty. Status and milliseconds are whole numbers written with the digits 0-9. Skip every other line. Logs are ASCII and at most 10,000 lines.
- Drop everything from the first `?` in a path. Lines with the same remaining path form one group, whatever the method.
- Each group becomes `{"path", "count", "errors", "p95_ms"}`. `errors` counts statuses of 500 or above.
- `p95_ms` is the nearest-rank 95th percentile: sort the times and take the one at position `ceil(0.95 * count)`, counting from 1.
- Sort by `count`, highest first, then by `path` in ascending order.
- A log with no valid lines gives `[]`.

The solver was given this `sample.log`:

```
2026-01-05T10:00:00 GET /home 200 12
2026-01-05T10:00:01 GET /home?ref=mail 200 30
2026-01-05T10:00:02 POST /login 500 95
not a log line
2026-01-05T10:00:03 GET /about 200 8
```
