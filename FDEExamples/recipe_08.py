# Author: Praveen Sattaru
# Answer sales questions consistently
def growth(metric, receipts, returns, prior):
    if metric != 'net sales':
        return 'clarify'
    if prior == 0:
        return receipts - returns, 'undefined'
    return 100 * (receipts - returns - prior) / prior
assert growth('net sales', 1200, 200, 800) == 25
assert growth('net sales', 1200, 200, 0) == (1000, 'undefined')
assert growth('', 1200, 200, 800) == 'clarify'
print("Recipe 08 passed")
