# Author: Praveen Sattaru
# Reconcile an ad proposal to its brief
def allowed(media, fee):
    if fee is None:
        return False
    return sum(media) + fee <= 1000000
assert not allowed([600000, 400000], 50000)
assert allowed([600000, 350000], 50000)
assert not allowed([600000, 350000], None)
print("Recipe 31 passed")
