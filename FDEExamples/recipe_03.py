# Author: Praveen Sattaru
# Take manuals into a dead zone
pack = {('P8', 4, 'alignment'): ('D', 17)}
def lookup(model, firmware):
    key = (model, firmware, 'alignment')
    return pack.get(key, 'queue for service')
assert lookup('P8', 4) == ('D', 17)
assert lookup('P8B', 4) == 'queue for service'
assert lookup('P8', 5) == 'queue for service'
print("Recipe 03 passed")
