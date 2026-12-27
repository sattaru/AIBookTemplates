# Author: Praveen Sattaru
# Choose among similar internal tools
def choose(intent, status, write_ok):
    if intent == 'locate':
        return 'track'
    if intent == 'move' and status == 'open' and write_ok:
        return 'request confirmation'
    return 'review'
assert choose('locate', 'delivered', True) == 'track'
assert choose('move', 'delivered', True) == 'review'
assert choose('move', 'open', False) == 'review'
print("Recipe 13 passed")
