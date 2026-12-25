# Task: write a number in another base

`solution.py` must define `to_base(n, base)`. `n` is an integer between -10**100 and 10**100, and `base` is an integer from 2 to 36.

- Return `n` written in that base as a string. Digits above 9 are the lowercase letters `a` to `z`.
- A negative number is `-` followed by its absolute value in that base. Zero is `"0"`.
- There is no prefix and there are no leading zeros.

Example: `to_base(-255, 16)` returns `"-ff"`.
