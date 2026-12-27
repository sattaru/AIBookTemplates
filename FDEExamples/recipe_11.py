# Author: Praveen Sattaru
# Issue one credit per service outage
posted = {}
def credit(account, outage, channel):
    key = (account, outage)
    if key not in posted:
        posted[key] = (len(posted) + 1, 1200)
    return posted[key]
assert credit('A', 7, 'chat') == credit('A', 7, 'phone')
assert credit('A', 8, 'chat')[0] == 2
assert sum(v for _, v in posted.values()) == 2400
print("Recipe 11 passed")
