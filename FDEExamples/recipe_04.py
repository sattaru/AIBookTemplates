# Author: Praveen Sattaru
# Respect access in enterprise search
def deliver(used, allowed_now):
    if allowed_now is None:
        return 'hold'
    return 'send' if used <= allowed_now else 'rebuild'
sources = {'terms', 'memo'}
assert deliver(sources, sources) == 'send'
assert deliver(sources, {'terms'}) == 'rebuild'
assert deliver(sources, None) == 'hold'
print("Recipe 04 passed")
