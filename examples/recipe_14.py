# Author: Praveen Sattaru
# Book across a clock change
offsets = {'Mar 03': -5, 'Mar 10': -4}
local = {day: 10 + diff for day, diff in offsets.items()}
assert list(local.values()) == [5, 6]
busy = {'Mar 10'}
def book(partial):
    if busy and not partial:
        return []
    return [day for day in local if day not in busy]
assert book(True) == ['Mar 03']
assert book(False) == []
print("Recipe 14 passed")
