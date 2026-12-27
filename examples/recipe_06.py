# Author: Praveen Sattaru
# Route multilingual support tickets
def route(intents, score):
    if len(intents) != 1 or not 0.85 <= score <= 1:
        return 'review'
    return intents[0]
assert route(['card'], 0.93) == 'card'
assert route(['card', 'bag'], 0.98) == 'review'
assert route(['card'], 0.81) == 'review'
assert route(['card'], float('nan')) == 'review'
print("Recipe 06 passed")
