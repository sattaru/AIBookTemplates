# Author: Praveen Sattaru
# Rebook after a silent timeout
sent, ready, wallet = [], {}, {}
def tap(key, now):
    if key not in ready:
        sent.append(key)
        ready[key] = now + 30
    return 'pending'
def poll(key, now):
    if now >= ready[key]: wallet[key] = 'T9'
    return wallet
assert tap('EX7', 0) == tap('EX7', 1) == 'pending'
assert not poll('EX7', 29)
assert poll('EX7', 30) == {'EX7':'T9'} and sent == ['EX7']
print("Recipe 09 passed")
