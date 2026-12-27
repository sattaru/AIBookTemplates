# Author: Praveen Sattaru
# Scope a warehouse pilot
events = [('21:01', '21:01', 'requested'),
          ('21:03', '21:09', 'done')]
def visible(cutoff):
    known = [(t,v) for t,seen,v in events
             if t <= cutoff and seen <= cutoff]
    return max(known)[1] if known else 'unknown'
assert visible('21:04') == 'requested'
assert visible('21:10') == 'done'
assert visible('21:00') == 'unknown'
print("Recipe 01 passed")
