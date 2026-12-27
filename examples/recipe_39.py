# Author: Praveen Sattaru
# Protect a two-person delivery slot
def fits(start, duration, ends, deadline):
    return (len(ends) == 2 and duration > 0 and
            start + duration <= min(*ends, deadline))
assert not fits(885, 30, [960, 900], 960)
assert fits(885, 30, [960, 915], 960)
assert not fits(885, 30, [960], 960)
print("Recipe 39 passed")
