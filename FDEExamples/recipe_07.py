# Author: Praveen Sattaru
# Read a freight manifest twice
rows = [('item', 12), ('item', 18),
        ('carry', 30), ('item', 7)]
def check(pages, declared):
    if pages != {1, 2}:
        return 'hold'
    count = sum(n for kind, n in rows if kind == 'item')
    return 'pass' if count == declared else 'hold'
assert check({1, 2}, 37) == 'pass'
assert check({2}, 37) == 'hold'
rows[-1] = ('item', 8)
assert check({1, 2}, 37) == 'hold'
print("Recipe 07 passed")
