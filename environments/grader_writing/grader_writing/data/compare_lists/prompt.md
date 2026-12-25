# Task: compare two lists of records

`python solution.py <old.json> <new.json> <out.json>` reports what changed between two JSON files.

- Each input is a list of at most 500 objects. Every object has an `"id"`, a string that is unique within its file. All other values are strings, `null`, or lists of strings.
- Write `{"added": [...], "removed": [...], "changed": {...}}`.
- `added` lists the ids found only in the new file, and `removed` the ids found only in the old file. Both are in ascending ASCII order.
- `changed` has one entry for each id that is in both files with a difference. It maps the id to the names of the fields that differ, in ascending ASCII order.
- A field differs if its values are not equal, or if only one of the two records has it, even with the value `null`. Lists are equal only if they hold the same strings in the same order. The order of records and of fields does not matter.

Example: old `[{"id": "a", "x": "1"}, {"id": "b"}]` and new `[{"id": "a", "x": "2"}, {"id": "c"}]` give `{"added": ["c"], "removed": ["b"], "changed": {"a": ["x"]}}`.
