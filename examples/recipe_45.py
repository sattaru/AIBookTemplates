# Author: Praveen Sattaru
# Compare coding tools on paired tasks
def effort(write, review, passed):
    return write + review if passed else None
a = effort(12, 40, True)
b = effort(25, 6, True)
assert a == 52 and b == 31
assert b < a
assert effort(5, 0, False) is None
print("Recipe 45 passed")
