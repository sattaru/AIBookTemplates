# Author: Praveen Sattaru
# Price a week of suggested meals
def quote(amounts):
    grams = sum(amounts)
    packs = (grams + 299) // 300
    return 26 + 4 * packs, 300 * packs - grams
assert quote([120, 160]) == (30, 20)
assert quote([120, 160, 20]) == (30, 0)
assert quote([120, 160, 30]) == (34, 290)
print("Recipe 27 passed")
