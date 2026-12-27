# Author: Praveen Sattaru
# Count waste events across frames
frames = [('A', 7), ('A', 7), ('A', 8), ('B', 7)]
def count(rows):
    return len(set(rows))
assert count(frames) == 3
assert count(frames + [('C', 7)]) == 4
assert count([]) == 0
print("Recipe 38 passed")
