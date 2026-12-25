# Task: normalize a path

`solution.py` must define `normalize(path)`, where `path` is a string of at most 300 characters that starts with `/`.

- Treat any run of slashes as one.
- Drop `.` parts. A `..` part removes the part before it, and does nothing at the root.
- Any other part is a name, including `...` and names that contain dots.
- Return the path starting with a single `/` and without a trailing slash. The root is `/`.

Example: `normalize("/a/./b/../c/")` returns `"/a/c"`.
