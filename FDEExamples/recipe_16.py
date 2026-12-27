# Author: Praveen Sattaru
# Hand a live case to a person
owner, generation = 'bot', 4
queued = generation
def can_send(token):
    return owner == 'bot' and token == generation
owner, generation = 'queue', 5
assert not can_send(queued)
for rep in ['Ana', 'Ben']:
    if owner == 'queue':
        owner = rep
assert owner == 'Ana'
assert not can_send(queued)
print("Recipe 16 passed")
