# Author: Praveen Sattaru
# Isolate holiday demand spikes
from statistics import median
def cases(base, offsets, event):
    if not event or len(offsets) < 3:
        return base
    return max(0, base + median(offsets))
assert cases(80, [60, 70, 220], True) == 150
assert cases(80, [60], True) == 80
assert cases(80, [60, 70, 220], False) == 80
print("Recipe 40 passed")
