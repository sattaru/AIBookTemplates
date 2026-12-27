# Author: Praveen Sattaru
# Catch a prompt regression before release
def eligible(tone_wins, violations, evaluated, unclear=0):
    return (evaluated == 80 and 40 <= tone_wins <= evaluated
            and violations == 0 and unclear == 0)
assert not eligible(55, 2, 80)
assert not eligible(80, 1, 80)
assert not eligible(55, 0, 79)
assert not eligible(39, 0, 80)
assert eligible(40, 0, 80)
assert not eligible(81, 0, 80)
assert not eligible(55, 0, 80, 1)
print("Recipe 20 passed")
