# Author: Praveen Sattaru
# Test whether a reminder sells tickets
assigned = 100
withdrawn = 4
holdout = 100
def lift(n):
    return round(100 * (12 / n - 10 / holdout), 2)
assert lift(assigned) == 2.0
assert lift(assigned - withdrawn) == 2.5
print("Recipe 32 passed")
