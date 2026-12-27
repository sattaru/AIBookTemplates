# Author: Praveen Sattaru
# Count the people who stopped replying
starts, independent, assisted = 1000, 700, 180
positive, respondents = 190, 200
def unknown(staff, incomplete=0):
    return starts - independent - staff - incomplete
assert positive / respondents == 0.95
assert independent / starts == 0.70
assert unknown(assisted) == 120
assert unknown(assisted + 20) == 100
assert unknown(180, 20) == 100
assert unknown(180)/starts > .10 >= unknown(200)/starts
print("Recipe 22 passed")
