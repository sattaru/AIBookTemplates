# Author: Praveen Sattaru
# Separate a complaint from its update
seen = set()
def propose(case, sender, msg):
    if (case, sender) != ('C7', 'R2') or msg in seen:
        return False
    seen.add(msg)
    return True
assert not propose('C7', 'R3', 'm1')
assert propose('C7', 'R2', 'm2')
assert not propose('C7', 'R2', 'm2')
print("Recipe 44 passed")
