# Author: Praveen Sattaru
# Keep the rush out of the live queue
orders = list(range(120)) + list(range(30))
unique = len(set(orders))
def admit(seconds):
    capacity = 6 * (seconds // 10)
    live = min(capacity, unique)
    return live, unique - live
assert unique == 120
assert admit(60) == (36, 84)
assert admit(35) == (18, 102)
print("Recipe 17 passed")
