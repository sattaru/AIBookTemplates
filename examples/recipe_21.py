# Author: Praveen Sattaru
# Compare a replacement model in shadow
improved = 6
misses = ['van', 'van']
difference_rate = (improved + len(misses)) / 200
def hold(classes):
    return sorted(set(classes))
assert difference_rate == 0.04
assert hold(misses) == ['van']
assert hold(['van', 'sedan']) == ['sedan', 'van']
upper = 1 - 0.05 ** (1 / 30)
assert 0.094 < upper < 0.096
print("Recipe 21 passed")
