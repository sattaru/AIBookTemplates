# Author: Praveen Sattaru
# Correct a live match story
current = {}
def update(event, version, goal):
    prior = current.get(event, (0, False))
    if version > prior[0]:
        current[event] = (version, goal)
update('G7', 1, True)
story_version = current['G7'][0]
update('G7', 2, False)
update('G7', 1, True)
assert current['G7'] == (2, False)
assert story_version != current['G7'][0]
print("Recipe 34 passed")
