# Task: apply transactions to accounts

`python solution.py <in.csv> <out.json>` applies transactions in order.

- Each line of the input is `account,amount`. The account is one or more letters, and the amount is a whole number that may be negative. There is no header, and every line is valid. The file has at most 5,000 lines and may be empty.
- Every account starts at 0. A transaction that would take its account below 0 is rejected and changes nothing. Reaching exactly 0 is fine.
- Write `{"balances": {...}, "rejected": [...]}`. `balances` maps every account named in the file to its final balance, even if all of its transactions were rejected. `rejected` lists the line numbers of rejected transactions in ascending order, counting from 1.

Example: the lines `ann,5`, `bob,-1`, `ann,-5` give `{"balances": {"ann": 0, "bob": 0}, "rejected": [2]}`.
