# Task: reserve stock for orders

`solution.py` must define a class `StockRoom()` that starts empty. Item and order names are strings.

- `receive(item, n)` adds `n` units of an item and returns `None`. `n` is an integer from 1 to 1,000.
- `available(item)` returns how many units are in the room and not reserved. An unknown item has 0.
- `reserve(order, items)` reserves units for an order. `items` is a dictionary from 1 to 10 item names to integers from 1 to 1,000. If every item has enough available units, reserve them all and return `True`. Otherwise reserve nothing and return `False`. It also returns `False`, changing nothing, if that order currently holds a reservation.
- `cancel(order)` ends an order's reservation, makes its units available again and returns `True`. `ship(order)` ends the reservation, takes its units out of the room for good and returns `True`. Both return `False` if the order holds no reservation.
- After `cancel` or `ship`, the same order name can be used again.

Example: after `receive("pen", 5)` and `reserve("o1", {"pen": 3})`, `available("pen")` returns `2`.
