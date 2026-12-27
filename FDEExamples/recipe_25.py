# Author: Praveen Sattaru
# Find the right aisle in the right store
aisles = {(12, "tap"): 3, (18, "tap"): 7}
def locate(saved, scan, sku):
    if saved != scan:
        return "confirm store"
    return aisles.get((scan, sku), "ask staff")
assert locate(12, 18, "tap") == "confirm store"
assert locate(18, 18, "tap") == 7
del aisles[18, "tap"]
assert locate(18, 18, "tap") == "ask staff"
assert locate(12, 12, "tap") == 3
print("Recipe 25 passed")
