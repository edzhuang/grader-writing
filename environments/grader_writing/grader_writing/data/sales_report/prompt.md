# Task: add up sales by region

`python solution.py <in.csv> <out.json>` summarizes orders.

- The first line of the input is a header with the column names `region`, `units`, `price` and `status`, each exactly once, **in any order**. At most 2,000 rows follow. Lines end with `\n`, and there are no blank lines. No value contains commas, quotes or spaces.
- `units` and `price` are whole numbers from 0 to 1,000,000. `price` is the price of one unit in cents. `region` is one or more letters, and case matters. `status` is `paid`, `open` or `void`.
- Use only rows whose status is `paid`. Write an object with one entry per region that has at least one paid row: `{"orders": number of rows, "units": total units, "cents": total of units times price}`.
- If there are no paid rows, write `{}`. Key order and spacing do not matter.

Example: the lines `region,units,price,status`, `east,2,50,paid`, `east,1,30,paid`, `west,4,10,open` give `{"east": {"orders": 2, "units": 3, "cents": 130}}`.
