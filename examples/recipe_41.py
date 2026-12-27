# Author: Praveen Sattaru
# Prioritize a stock recount
rows = [('pears', .6, 10, True), ('figs', .8, 5, True)]
def rank(data):
    scores = [(p*n, k) for k, p, n, fresh in data if fresh]
    return [k for _, k in sorted(scores, reverse=True)]
assert rank(rows) == ['pears', 'figs']
rows[0] = ('pears', .6, 10, False)
assert rank(rows) == ['figs']
print("Recipe 41 passed")
