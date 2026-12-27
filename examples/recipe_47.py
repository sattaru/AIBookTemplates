# Author: Praveen Sattaru
# Flag a clause against the right playbook
def ready(version, pages, read):
    return version == 'M3' and bool(pages) and pages <= read
packet = {1, 2}
assert ready('M3', packet, packet)
assert not ready('M2', packet, packet)
assert not ready('M3', packet, {1})
print("Recipe 47 passed")
