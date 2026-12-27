# Author: Praveen Sattaru
# Find the silence in a voice call
def latency(complete, lookup):
    if not complete:
        return 'wait'
    return 320 + 90 + lookup + 180
assert latency(False, 210) == 'wait'
assert latency(True, 210) == 800
assert latency(True, 410) == 1000
print("Recipe 18 passed")
