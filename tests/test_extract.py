"""Finding the grader in a reply. Run: python tests/test_extract.py"""
from grader_writing.taskset import extract
CASES = {
    "one block": ("Here:\n```python\nx = 1\n```\nDone.", "x = 1\n"),
    "no language tag": ("```\nx = 1\n```", "x = 1\n"),
    "last of two drafts": ("```python\nx = 1\n```\nWait.\n```python\nx = 2\n```", "x = 2\n"),
    "final block opens mid-line": ("```python\nx = 1\n```\nWait.\n```\nhint\n```\nFinal answer.<|content|>```python\nx = 2\n```", "x = 2\n"),
    "Windows line endings": ("```python\r\nx = 1\r\n```", "x = 1\n"),
    "after thinking": ("```python\nx = 1\n```</think>\n```python\nx = 2\n```", "x = 2\n"),
    "cut off": ("```python\nx = 1\n", None),
    "no code": ("I cannot do this.", None),
}
bad = 0
for name, (reply, want) in CASES.items():
    got = extract(reply); bad += got != want
    print("ok " if got == want else "BAD", name, "" if got == want else repr(got))
raise SystemExit(bool(bad))
