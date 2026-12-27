# Author: Praveen Sattaru
# Expand one branch at a time
counts = [(100, 0), (100, 0), (100, 0), (100, 2)]
def status(n, errors, minutes, baseline):
    if errors or minutes > baseline:
        return 'pause'
    return 'ready' if n >= 100 else 'wait'
assert sum(e for n, e in counts) / 400 == 0.005
assert status(100, 2, 8, 10) == 'pause'
assert status(100, 0, 11, 10) == 'pause'
assert status(100, 0, 9, 10) == 'ready'
assert status(0, 0, 0, 10) == 'wait'
print("Recipe 24 passed")
