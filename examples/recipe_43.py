# Author: Praveen Sattaru
# Summarize a file within its workspace
def visible(sources, grants):
    return bool(sources) and sources <= grants
both = {'A', 'B'}
assert visible(both, both)
assert not visible(both, {'A'})
assert not visible(set(), both)
print("Recipe 43 passed")
