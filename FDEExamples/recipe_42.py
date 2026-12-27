# Author: Praveen Sattaru
# Recover a bakery sellout signal
def bounds(sold, peers):
    if len(peers) < 3:
        return sold, None
    return sold + min(peers), sold + max(peers)
assert bounds(50, [8, 10, 16]) == (58, 66)
assert bounds(50, [8]) == (50, None)
print("Recipe 42 passed")
