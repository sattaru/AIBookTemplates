# Author: Praveen Sattaru
# Check what a product photo can prove
photo = {'texture': 'ribbed', 'material': 'wool'}
spec = {'material': 'acrylic'}
def supported(key, value):
    source = photo if key == 'texture' else spec
    return key in source and source[key] == value
assert supported('texture', 'ribbed')
assert not supported('material', 'wool')
assert supported('material', 'acrylic')
spec.clear()
assert not supported('material', 'wool')
print("Recipe 29 passed")
