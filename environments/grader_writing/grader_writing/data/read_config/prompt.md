# Task: read a config file

`python solution.py <in.ini> <out.json>` turns a config file into JSON. The file is plain ASCII with at most 500 lines ending in `\n`, and may be empty. It contains no tabs.

- Remove spaces at both ends of every line. Skip lines that are then empty or start with `#`.
- A line like `[name]` starts the section `name`. Section names are lowercase letters. If a section appears again, it continues the earlier one.
- Every other line is `key = value`. It is split at the **first** `=`, and spaces around the key and the value are removed. A key is never empty, and never starts with `#` or `[`. A value may be empty, and may contain `=`, `#` and spaces.
- Settings before the first section line belong to the section `main`.
- If a key appears again in the same section, the last value counts. Values are always written as strings.
- Write an object from section names to objects of settings. Include sections without settings as `{}`, but include `main` only if it has settings or a `[main]` line. Key order and spacing do not matter.

Example: the lines `a = 1`, `[web]`, `url = x?y=2` give `{"main": {"a": "1"}, "web": {"url": "x?y=2"}}`.
