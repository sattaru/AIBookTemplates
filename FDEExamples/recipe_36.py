# Author: Praveen Sattaru
# Test a synthetic defect library
reserved = {'B7', 'B8'}
def allowed(parents):
    return bool(parents) and reserved.isdisjoint(parents)
assert allowed({'A1'})
assert not allowed({'A1', 'B8'})
assert not allowed(set())
print("Recipe 36 passed")
