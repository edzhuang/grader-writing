# Task: add business days to a date

`solution.py` must define `add_business_days(start, n, holidays)`.

- `start` is a date string like `"2024-03-01"`. `n` is an integer from 0 to 300. `holidays` is a list of at most 100 date strings, in any order. All dates are valid and between 2000 and 2050.
- A business day is a Monday to Friday that is not in `holidays`.
- Return the `n`th business day after `start`, as a date string in the same format. `start` itself never counts, whether or not it is a business day.
- If `n` is 0, return `start` unchanged, even if it is not a business day.
- A holiday may fall on a weekend, and may be listed twice. Do not modify the arguments.

Example: 2024-03-01 is a Friday, so `add_business_days("2024-03-01", 2, ["2024-03-04"])` returns `"2024-03-06"`.
