# Author: Praveen Sattaru
# Keep a gift shortlist in budget
rows = [('A','red',39), ('B','blue',59), ('C','blue',50)]
def select(inclusive):
    return [sku for sku, color, price in rows
            if color == 'blue'
            and (price < 50 or inclusive and price == 50)]
assert select(False) == []
assert select(True) == ['C']
print("Recipe 28 passed")
