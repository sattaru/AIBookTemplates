# Author: Praveen Sattaru
# Resume supplier onboarding after weeks
training_complete = True
name_revision = 3
def active(approved_revision):
    return training_complete and approved_revision == name_revision
assert not active(2)
assert active(3)
name_revision = 4
assert not active(3)
assert training_complete
print("Recipe 12 passed")
