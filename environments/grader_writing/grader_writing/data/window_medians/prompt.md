# Task: median of every window

`solution.py` must define `medians(nums, k)`. `nums` is a list of 1 to 300 integers and `k` is an integer from 1 to `len(nums)`.

- A window is `k` neighbouring values. There are `len(nums) - k + 1` of them, from left to right.
- The median is the middle value of the sorted window, or the average of the two middle values if `k` is even.
- To avoid fractions, return a list with **twice** the median of each window, as integers. Values can be as large as 10**18, and results must be exact.
- Do not modify the arguments.

Example: `medians([1, 5, 2, 4], 3)` returns `[4, 8]`, because the medians are 2 and 4. `medians([1, 2], 2)` returns `[3]`.
