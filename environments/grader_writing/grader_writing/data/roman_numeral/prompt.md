# Task: write a number in Roman numerals

`solution.py` must define `to_roman(n)`, where `n` is an integer from 1 to 3999. It returns the standard Roman numeral as an uppercase string.

- The symbols are `I` 1, `V` 5, `X` 10, `L` 50, `C` 100, `D` 500 and `M` 1000, written from largest to smallest.
- 4, 9, 40, 90, 400 and 900 are written `IV`, `IX`, `XL`, `XC`, `CD` and `CM`. No other subtractive pair is used, so 49 is `XLIX`, not `IL`.

Example: `to_roman(1994)` returns `"MCMXCIV"`.
