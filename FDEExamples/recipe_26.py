# Author: Praveen Sattaru
# Stop a caller from bouncing between desks
tried = set()
def route(call, desk, staffed):
    if not staffed or call in tried:
        return "operator"
    tried.add(call)
    return desk
assert route(7, "rental", True) == "rental"
for _ in range(2):
    assert route(7, "rental", True) == "operator"
assert route(7, "returns", True) == "operator"
assert route(8, "rental", False) == "operator"
assert route(9, "rental", True) == "rental"
print("Recipe 26 passed")
