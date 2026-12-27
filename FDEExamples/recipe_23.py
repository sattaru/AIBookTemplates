# Author: Praveen Sattaru
# Contain a wave of bad recommendations
all_ids = set(range(42))
sent = set(range(30, 42))
bad = set(range(6)) | {30, 31}
def split(sent):
    return len(bad - sent), len(bad & sent), len(all_ids - bad)
assert split(sent) == (6, 2, 34)
assert split(sent | {0}) == (5, 3, 34)
assert sum(split(sent)) == 42
print("Recipe 23 passed")
