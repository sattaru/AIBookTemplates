# Author: Praveen Sattaru
# When purchase approval expires
from datetime import datetime, timedelta, timezone
expiry = datetime(2026, 6, 3, 9, tzinfo=timezone.utc)
early = expiry - timedelta(seconds=2)
approved = ('pump', 1, 800)
def allowed(item, now):
    return item == approved and now < expiry
assert allowed(approved, early)
assert not allowed(approved, expiry)
assert not allowed(approved, early + timedelta(days=1))
assert not allowed(('pump', 1, 825), early)
assert not allowed(('pump', 2, 800), early)
print("Recipe 10 passed")
