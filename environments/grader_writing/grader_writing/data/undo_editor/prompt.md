# Task: text editor with undo

`solution.py` must define a class `Editor()` that starts with empty text.

- `insert(s)` adds the string `s` at the end. `delete(n)` removes the last `n` characters, or all of them if there are fewer. `n` is 0 or more. Both return `None`.
- `text()` returns the current text.
- `undo()` reverts the latest edit that is still in effect and returns `True`, or returns `False` if there is none.
- `redo()` reapplies the latest undone edit and returns `True`, or returns `False` if there is none.
- A new edit discards everything that could be redone.
- An `insert` or `delete` that leaves the text unchanged is not an edit. It cannot be undone and does not affect redo.

Example: after `insert("ab")`, `delete(1)` and `undo()`, `text()` returns `"ab"`.
