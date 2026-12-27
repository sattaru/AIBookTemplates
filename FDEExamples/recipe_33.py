# Author: Praveen Sattaru
# Resolve conflicting venue policies
def doors(day, notices):
    times = {t for d, t in notices if d == day}
    if not times:
        return 19
    return times.pop() if len(times) == 1 else None
records = [('Fri', 18)]
assert doors('Fri', records) == 18
assert doors('Sat', records) == 19
records.append(('Fri', 17))
assert doors('Fri', records) is None
print("Recipe 33 passed")
