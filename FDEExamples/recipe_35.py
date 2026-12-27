# Author: Praveen Sattaru
# Catch glare before grading a rotor
required = {'shoulder', 'groove'}
def missing(views):
    return required.difference(*views)
a, b = {'shoulder'}, {'groove'}
assert not missing([a, b])
assert missing([a, a]) == {'groove'}
assert missing([]) == required
print("Recipe 35 passed")
