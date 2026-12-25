# Task: find free time in a calendar

`solution.py` must define `free_slots(busy, start, end, length)`.

- All times, including those in `busy`, are whole minutes from 0 to 1440, with `start < end`. `length` is a positive integer.
- `busy` is a list of at most 100 `[from, to]` meetings with `from < to`, in any order. Meetings may overlap, and may lie partly or fully outside `start` to `end`.
- A free slot is a longest possible stretch between `start` and `end` that no meeting overlaps. A slot may touch a meeting at its ends.
- Return the free slots that last at least `length` minutes, as `[from, to]` lists in time order. Do not modify the arguments.

Example: `free_slots([[60, 90], [120, 180]], 0, 200, 30)` returns `[[0, 60], [90, 120]]`.
