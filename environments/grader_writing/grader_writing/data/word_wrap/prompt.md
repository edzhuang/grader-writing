# Task: wrap text

`solution.py` must define `wrap(text, width)`. `text` is an ASCII string of at most 2,000 characters whose only whitespace is spaces and `\n`. `width` is a positive integer.

- Words are separated by any run of whitespace. Join words with single spaces.
- Fill each line with as many words as fit in `width` characters before starting the next one.
- A word longer than `width` goes on its own line, unbroken. Words are never split, including at hyphens.
- Return the list of lines, with no leading or trailing spaces. Text without words gives `[]`.

Example: `wrap("the quick  fox", 9)` returns `["the quick", "fox"]`.
