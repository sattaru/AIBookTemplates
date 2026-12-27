# Author: Praveen Sattaru
# Distinguish a motion from a vote
results = {('M1', 1): 'passed', ('M2', 1): 'deferred'}
def outcome(motion, revision):
    return results.get((motion, revision), 'open')
assert outcome('M1', 2) == 'open'
assert outcome('M2', 1) == 'deferred'
assert outcome('M3', 1) == 'open'
print("Recipe 48 passed")
