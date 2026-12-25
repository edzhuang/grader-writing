# Task: find the most common words

`solution.py` must define `top_words(text, k)`. `text` is an ASCII string of at most 5,000 characters and `k` is an integer from 1 to 50.

- A word is a longest possible run of the letters `a` to `z`, in either case. Every other character separates words, so `don't` holds the words `don` and `t`.
- Words that differ only in case are the same word. Report them in lowercase.
- Return the `k` most common words as `[word, count]` lists, highest count first. Words with equal counts are in alphabetical order.
- If there are fewer than `k` different words, return all of them.

Example: `top_words("The cat, the DOG", 2)` returns `[["the", 2], ["cat", 1]]`.
