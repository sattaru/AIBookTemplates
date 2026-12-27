# Author: Praveen Sattaru
# Protect the label in a generated ad
def fits(market, box):
    x, y, right, bottom = box
    return (market == 'FR' and 0 <= x < right <= 600
            and 0 <= y < bottom <= 900)
assert fits('FR', (20, 40, 550, 900))
assert not fits('FR', (20, 40, 550, 901))
assert not fits('DE', (20, 40, 550, 899))
print("Recipe 30 passed")
