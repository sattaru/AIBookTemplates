# Author: Praveen Sattaru
# Choose a model by cost per accepted job
from fractions import Fraction
def cents(spend, minutes, n):
    return Fraction(spend + 50 * minutes, n) if n > 0 else None
def switch(old, new, drop_pp):
    if not old or old < 0 or new is None or new < 0:
        return False
    return new * 10 <= old * 9 and drop_pp < 1
assert cents(800, 4, 100) == 10 and cents(300, 16, 100) == 11
assert cents(300, 14, 100) == 10 and cents(300, 14, 0) is None
assert switch(20, 18, 0) and not switch(8, 8, 0)
assert switch(10, 9, 0.9) and not switch(10, 9, 1)
assert not switch(0, 0, 0) and not switch(10, None, 0)
print("Recipe 19 passed")
