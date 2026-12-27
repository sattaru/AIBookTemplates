# Author: Praveen Sattaru
# Undo a bulk catalog edit
labels = {'A': 'batch', 'B': 'manual', 'C': 'batch'}
revs = {'A': 2, 'B': 3, 'C': 2}
description = {'C': 'new copy'}
def undo():
    changed = [k for k in revs if revs[k] == 2]
    for k in changed:
        labels[k], revs[k] = 'old ' + k, 3
    return changed
assert undo() == ['A', 'C'] and undo() == []
assert labels == {'A':'old A','B':'manual','C':'old C'}
assert description['C'] == 'new copy'
print("Recipe 15 passed")
