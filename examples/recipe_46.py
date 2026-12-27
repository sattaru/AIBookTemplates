# Author: Praveen Sattaru
# Retire stale code review comments
def digest(head, rows):
    return {(f, n, r) for v, f, n, r in rows if v == head}
old = (1, 'a.py', 8, 'names')
new = (2, 'b.py', 8, 'names')
assert digest(2, [old, new, new]) == {new[1:]}
assert digest(3, [old, new]) == set()
print("Recipe 46 passed")
