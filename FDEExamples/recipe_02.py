# Author: Praveen Sattaru
# Reconcile stock across pack sizes
rules = {'A': (12, 10), 'B': (8, 10)}
lines = [('A', 2), ('B', 3), ('C', 1)]
total, held = 0, []
for lot, cases in lines:
    if lot not in rules:
        held.append(lot)
        continue
    boxes, pieces = rules[lot]
    total += cases * boxes * pieces
assert (total, held) == (480, ['C'])
print("Recipe 02 passed")
