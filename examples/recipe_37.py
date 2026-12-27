# Author: Praveen Sattaru
# Find gaps in inspection rounds
photos = [('A', 2, True), ('A', 2, True),
          ('B', 2, False), ('B', 1, True)]
def gaps(day):
    seen = {k for k, d, ok in photos if d == day and ok}
    return {'A', 'B'} - seen
assert gaps(2) == {'B'}
assert gaps(1) == {'A'}
print("Recipe 37 passed")
