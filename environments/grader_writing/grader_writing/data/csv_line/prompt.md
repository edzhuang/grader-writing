# Task: parse one CSV line

`solution.py` must define `parse_line(line)`, which returns the list of field strings in one line of CSV.

- Fields are separated by commas. Spaces belong to the field.
- A field may be wrapped in double quotes. The quotes are not part of the value, the field may then contain commas, and `""` inside it stands for one `"`.
- Empty fields count, so `a,,` has three fields and an empty line has one empty field.
- The line is always well formed, at most 1,000 characters, and contains no line breaks. A quote appears only in a quoted field.

Example: `parse_line('a,"b,c",d')` returns `["a", "b,c", "d"]`.
