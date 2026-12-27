# Author: Praveen Sattaru
# Retire a policy everywhere
versions = [('2026-06-01', 'A', 30),
            ('2026-07-01', 'B', 14)]
def terms(day):
    matches = [v for v in versions if v[0] <= day]
    return max(matches)[1:] if matches else None
assert terms('2026-06-30') == ('A', 30)
assert terms('2026-07-01') == ('B', 14)
assert terms('2026-05-31') is None
print("Recipe 05 passed")
