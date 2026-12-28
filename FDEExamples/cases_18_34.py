"""Applied field exercises 18 through 34. All amounts in cents unless stated."""
# Author: Praveen Sattaru
from fractions import Fraction

__author__ = "Praveen Sattaru"
CASES = {}


def case_18(complete, lookup_ms, playback_buffer_ms, budget_ms):
    """Do not start the reply until the caller has finished the number."""
    if not complete:
        return {"action": "wait", "silence_ms": None}
    delay = 320 + 90 + lookup_ms + 180 + playback_buffer_ms
    return {"action": "investigate" if delay > budget_ms else "reply",
            "silence_ms": delay}


CASES[18] = (case_18, [
    ("Fast lookup", dict(complete=True, lookup_ms=110, playback_buffer_ms=40, budget_ms=800),
     dict(action="reply", silence_ms=740)),
    ("Gateway adds delay", dict(complete=True, lookup_ms=210, playback_buffer_ms=90, budget_ms=800),
     dict(action="investigate", silence_ms=890)),
    ("Exactly on budget", dict(complete=True, lookup_ms=210, playback_buffer_ms=0, budget_ms=800),
     dict(action="reply", silence_ms=800)),
    ("Pause between digits", dict(complete=False, lookup_ms=0, playback_buffer_ms=0, budget_ms=800),
     dict(action="wait", silence_ms=None)),
])


def case_19(cards, original, candidate, rate_cents):
    """Each route supplies [fees including retries, minutes, accepted, first pass]."""
    def measure(route):
        fees, minutes, approved, first = route
        if min(fees, minutes, rate_cents) < 0 or not (0 <= first <= approved <= cards and approved):
            return None
        return Fraction(fees + minutes * rate_cents, approved)
    old, new = measure(original), measure(candidate)
    if not old or new is None:
        return {"action": "hold", "reason": "insufficient data"}
    if new * 10 > old * 9:
        return {"action": "hold", "reason": "cost"}
    if (original[3] - candidate[3]) * 100 >= cards:
        return {"action": "hold", "reason": "quality"}
    return {"action": "pilot", "reason": "both gates passed"}


CASES[19] = (case_19, [
    ("Simpler catalog", dict(cards=100, original=[800, 4, 100, 96], candidate=[300, 10, 100, 96], rate_cents=50),
     dict(action="pilot", reason="both gates passed")),
    ("Multipack repairs", dict(cards=100, original=[800, 4, 100, 96], candidate=[300, 16, 100, 96], rate_cents=50),
     dict(action="hold", reason="cost")),
    ("Exactly ten percent savings", dict(cards=200, original=[3600, 8, 200, 194], candidate=[3000, 12, 200, 193], rate_cents=50),
     dict(action="pilot", reason="both gates passed")),
    ("Exactly one point lost", dict(cards=100, original=[800, 4, 100, 96], candidate=[300, 12, 100, 95], rate_cents=50),
     dict(action="hold", reason="quality")),
    ("Zero accepted", dict(cards=100, original=[800, 4, 100, 96], candidate=[300, 12, 0, 0], rate_cents=50),
     dict(action="hold", reason="insufficient data")),
])


def case_20(evaluated, tone_wins, promises, calendar):
    """Check each [district, weekday] commitment against the frozen calendar."""
    blocked = sorted({district for district, day in promises
                      if day not in calendar.get(district, [])})
    return {"release": evaluated == 80 and 40 <= tone_wins <= evaluated and not blocked,
            "blocked": blocked}


CASES[20] = (case_20, [
    ("Supported pickup", dict(evaluated=80, tone_wins=54, promises=[["West", "Sat"]], calendar={"West": ["Sat"]}),
     dict(release=True, blocked=[])),
    ("Weekend promise", dict(evaluated=80, tone_wins=70, promises=[["East", "Sat"]], calendar={"East": ["Mon"]}),
     dict(release=False, blocked=["East"])),
    ("Half prefer tone", dict(evaluated=80, tone_wins=40, promises=[["East", "Mon"]], calendar={"East": ["Mon"]}),
     dict(release=True, blocked=[])),
    ("Unknown district", dict(evaluated=80, tone_wins=40, promises=[["Hill", "Mon"]], calendar={}),
     dict(release=False, blocked=["Hill"])),
])


def case_21(inspections, improvements, missed_classes, can_write):
    """Block any shadow run capable of opening real inspection tickets."""
    if can_write or inspections <= 0 or improvements < 0 or improvements + len(missed_classes) > inspections:
        return {"action": "block"}
    return {"action": "review", "changed_pct": round(100 * (improvements + len(missed_classes)) / inspections, 2),
            "hold_classes": sorted(set(missed_classes))}


CASES[21] = (case_21, [
    ("Two missed van panels", dict(inspections=200, improvements=6, missed_classes=["van", "van"], can_write=False),
     dict(action="review", changed_pct=4, hold_classes=["van"])),
    ("Ticket credentials present", dict(inspections=200, improvements=6, missed_classes=[], can_write=True),
     dict(action="block")),
    ("No disagreements", dict(inspections=30, improvements=0, missed_classes=[], can_write=False),
     dict(action="review", changed_pct=0, hold_classes=[])),
])


def case_22(starts, independent, assisted, incomplete):
    """Classify unique trip outcomes, rejecting impossible counts."""
    missing = starts - independent - assisted - incomplete
    if starts <= 0 or min(independent, assisted, incomplete, missing) < 0:
        return {"action": "reconcile"}
    return {"action": "investigate" if missing * 10 > starts else "monitor",
            "unresolved": missing, "self_service_pct": round(100 * independent / starts, 2)}


CASES[22] = (case_22, [
    ("Counter outcomes recovered", dict(starts=1000, independent=700, assisted=220, incomplete=20),
     dict(action="monitor", unresolved=60, self_service_pct=70)),
    ("Travelers vanish", dict(starts=1000, independent=700, assisted=180, incomplete=0),
     dict(action="investigate", unresolved=120, self_service_pct=70)),
    ("Exactly ten percent unresolved", dict(starts=1000, independent=700, assisted=200, incomplete=0),
     dict(action="monitor", unresolved=100, self_service_pct=70)),
    ("Double counted rescues", dict(starts=100, independent=90, assisted=20, incomplete=0), dict(action="reconcile")),
])


def case_23(quotes, sent, blocked_pairs):
    """Each quote contains a list of [printer, accessory] pairs."""
    affected = sorted(q for q, items in quotes.items() if any(item in blocked_pairs for item in items))
    return {"contact": [q for q in affected if q in sent],
            "freeze": [q for q in affected if q not in sent], "unaffected": len(quotes) - len(affected)}


CASES[23] = (case_23, [
    ("Compatible quote", dict(quotes={"Q1": [["P1", "A2"]]}, sent=[], blocked_pairs=[["P1", "A1"]]),
     dict(contact=[], freeze=[], unaffected=1)),
    ("One sent and one saved", dict(quotes={"Q2": [["P1", "A1"]], "Q3": [["P1", "A1"]]}, sent=["Q2"], blocked_pairs=[["P1", "A1"]]),
     dict(contact=["Q2"], freeze=["Q3"], unaffected=0)),
    ("Duplicate items require one call", dict(quotes={"Q9": [["P1", "A1"], ["P1", "A1"]]}, sent=["Q9"], blocked_pairs=[["P1", "A1"]]),
     dict(contact=["Q9"], freeze=[], unaffected=0)),
])


def case_24(branches):
    """Rows contain [completed, impossible pickups, staff minutes, prior minutes]."""
    decisions = {}
    for branch, (completed, errors, minutes, baseline) in branches.items():
        if errors or minutes > baseline or min(completed, minutes, baseline) < 0:
            decisions[branch] = "pause"
        else:
            decisions[branch] = "ready" if completed >= 100 else "wait"
    return {"branches": decisions}


CASES[24] = (case_24, [
    ("Urban demand", dict(branches={"Central": [112, 0, 7, 9]}), dict(branches={"Central": "ready"})),
    ("Rural exceptions", dict(branches={"Hill": [100, 2, 8, 10], "Depot": [120, 0, 11, 10]}),
     dict(branches={"Hill": "pause", "Depot": "pause"})),
    ("One completion short", dict(branches={"A": [99, 0, 9, 9], "B": [100, 0, 9, 9]}),
     dict(branches={"A": "wait", "B": "ready"})),
])


def case_25(saved_store, scanned_store, response_store, sku, maps):
    if not scanned_store or saved_store != scanned_store:
        return {"action": "confirm store"}
    if scanned_store != response_store:
        return {"action": "discard response"}
    aisle = maps.get(response_store, {}).get(sku)
    if aisle is None:
        return {"action": "ask staff"}
    return {"action": "show aisle", "store": response_store, "aisle": aisle}


CASES[25] = (case_25, [
    ("Confirmed branch", dict(saved_store="18", scanned_store="18", response_store="18", sku="tap", maps={"18": {"tap": 7}}),
     dict(action="show aisle", store="18", aisle=7)),
    ("Old branch response", dict(saved_store="18", scanned_store="18", response_store="12", sku="tap", maps={"12": {"tap": 3}}),
     dict(action="discard response")),
    ("Product removed", dict(saved_store="18", scanned_store="18", response_store="18", sku="tap", maps={"18": {}}),
     dict(action="ask staff")),
    ("Scan conflicts", dict(saved_store="12", scanned_store="18", response_store="18", sku="tap", maps={}),
     dict(action="confirm store")),
])


def case_26(call_id, requested, staffed, transfer_log):
    """Return the proposed next step. Production needs atomic transfer claims."""
    if call_id in transfer_log or requested not in staffed or not call_id:
        return {"route": "operator", "claim": None}
    return {"route": requested, "claim": call_id}


CASES[26] = (case_26, [
    ("New rental call", dict(call_id="c7", requested="rental", staffed=["rental"], transfer_log=["c6"]),
     dict(route="rental", claim="c7")),
    ("Desk closed", dict(call_id="c7", requested="rental", staffed=[], transfer_log=[]),
     dict(route="operator", claim=None)),
    ("One transfer already used", dict(call_id="c7", requested="returns", staffed=["returns"], transfer_log=["c7"]),
     dict(route="operator", claim=None)),
])


def case_27(portions_g, pack_g, pack_cents, other_cents, budget_cents):
    grams = sum(portions_g)
    if pack_g <= 0 or min([pack_cents, other_cents, budget_cents] + portions_g) < 0:
        return {"action": "check quantities"}
    packs = (grams + pack_g - 1) // pack_g
    total = other_cents + pack_cents * packs
    return {"packs": packs, "leftover_g": packs * pack_g - grams, "total_cents": total,
            "within_budget": total <= budget_cents}


CASES[27] = (case_27, [
    ("Shared spinach", dict(portions_g=[120, 160], pack_g=300, pack_cents=400, other_cents=2600, budget_cents=3000),
     dict(packs=1, leftover_g=20, total_cents=3000, within_budget=True)),
    ("One gram over", dict(portions_g=[120, 181], pack_g=300, pack_cents=400, other_cents=2600, budget_cents=3000),
     dict(packs=2, leftover_g=299, total_cents=3400, within_budget=False)),
    ("Exact pack", dict(portions_g=[120, 180], pack_g=300, pack_cents=400, other_cents=2600, budget_cents=3000),
     dict(packs=1, leftover_g=0, total_cents=3000, within_budget=True)),
])


def case_28(variants, color, cap_cents, inclusive):
    """Filter [SKU, color, price, available quantity] before sorting by price."""
    matches = sorted([price, sku] for sku, shade, price, qty in variants
                     if shade == color and qty > 0 and price >= 0
                     and (price < cap_cents or (inclusive and price == cap_cents)))
    return {"skus": [sku for price, sku in matches]}


CASES[28] = (case_28, [
    ("Available blue scarves", dict(variants=[["A", "blue", 4500, 2], ["B", "blue", 3900, 1]], color="blue", cap_cents=5000, inclusive=False),
     dict(skus=["B", "A"])),
    ("Cheap variant unavailable", dict(variants=[["R", "red", 3900, 2], ["B", "blue", 4900, 0]], color="blue", cap_cents=5000, inclusive=True),
     dict(skus=[])),
    ("Strict limit", dict(variants=[["B", "blue", 5000, 1]], color="blue", cap_cents=5000, inclusive=False), dict(skus=[])),
    ("Inclusive limit", dict(variants=[["B", "blue", 5000, 1]], color="blue", cap_cents=5000, inclusive=True), dict(skus=["B"])),
])


def case_29(claims, photo, supplier):
    unsupported = []
    for field, value in claims.items():
        evidence = photo if field in ("texture", "pattern") else supplier
        if not value or evidence.get(field) != value:
            unsupported.append(field)
    return {"publish": bool(claims) and not unsupported, "review": sorted(unsupported)}


CASES[29] = (case_29, [
    ("Visible texture and verified material", dict(claims={"texture": "ribbed", "material": "acrylic"}, photo={"texture": "ribbed"}, supplier={"material": "acrylic"}),
     dict(publish=True, review=[])),
    ("Looks like wool", dict(claims={"material": "wool"}, photo={"material": "wool"}, supplier={"material": "acrylic"}),
     dict(publish=False, review=["material"])),
    ("No care instructions", dict(claims={"care": "wash"}, photo={"care": "wash"}, supplier={}),
     dict(publish=False, review=["care"])),
])


def case_30(market, artwork_market, label_box, safe_area):
    """Both rectangles use left, top, right, bottom pixel coordinates."""
    left, top, right, bottom = label_box
    x, y, x2, y2 = safe_area
    if not market or market != artwork_market:
        return {"action": "replace artwork"}
    if not (x <= left < right <= x2 and y <= top < bottom <= y2):
        return {"action": "reposition"}
    return {"action": "approve placement"}


CASES[30] = (case_30, [
    ("Approved French artwork", dict(market="FR", artwork_market="FR", label_box=[20, 40, 550, 880], safe_area=[0, 0, 600, 900]),
     dict(action="approve placement")),
    ("Wrong region", dict(market="FR", artwork_market="DE", label_box=[20, 40, 550, 880], safe_area=[0, 0, 600, 900]),
     dict(action="replace artwork")),
    ("Bottom edge", dict(market="FR", artwork_market="FR", label_box=[20, 40, 550, 900], safe_area=[0, 0, 600, 900]),
     dict(action="approve placement")),
    ("One pixel hidden", dict(market="FR", artwork_market="FR", label_box=[20, 40, 550, 901], safe_area=[0, 0, 600, 900]),
     dict(action="reposition")),
])


def case_31(media_cents, fee_cents, cap_cents):
    if any(cost is None or cost < 0 for cost in media_cents + [fee_cents, cap_cents]):
        return {"action": "verify costs"}
    balance = cap_cents - fee_cents - sum(media_cents)
    return {"action": "revise" if balance < 0 else "planner review", "balance_cents": balance}


CASES[31] = (case_31, [
    ("Headroom", dict(media_cents=[600000, 300000], fee_cents=50000, cap_cents=1000000),
     dict(action="planner review", balance_cents=50000)),
    ("Fee outside brief", dict(media_cents=[600000, 400000], fee_cents=50000, cap_cents=1000000),
     dict(action="revise", balance_cents=-50000)),
    ("All funds allocated", dict(media_cents=[600000, 350000], fee_cents=50000, cap_cents=1000000),
     dict(action="planner review", balance_cents=0)),
    ("Fee missing", dict(media_cents=[600000], fee_cents=None, cap_cents=1000000), dict(action="verify costs")),
])


def case_32(reminder, holdout, orders, withdrawn):
    """Keep withdrawals in assigned denominators. Count each buyer once."""
    exposed, control = set(reminder), set(holdout)
    if not exposed or not control or exposed & control:
        return {"action": "repair assignment"}
    buyers = set(orders)
    difference = Fraction(len(exposed & buyers), len(exposed)) - Fraction(len(control & buyers), len(control))
    return {"lift_pp": round(float(difference * 100), 2), "suppress": sorted(exposed & set(withdrawn))}


CASES[32] = (case_32, [
    ("Withdrawal stays assigned", dict(reminder=[1, 2, 3, 4], holdout=[5, 6, 7, 8], orders=[1, 1, 2, 8], withdrawn=[3]),
     dict(lift_pp=25.0, suppress=[3])),
    ("Overlapping cohorts", dict(reminder=[1, 2], holdout=[2, 3], orders=[2], withdrawn=[]), dict(action="repair assignment")),
    ("No extra buyers", dict(reminder=[1, 2], holdout=[3, 4], orders=[1, 3], withdrawn=[]), dict(lift_pp=0.0, suppress=[])),
])


def case_33(event, notices, default_time):
    """Use the resolved performance identifier and approved notices only."""
    times = {time for performance, time, approved in notices if performance == event and approved}
    if not event or len(times) > 1:
        return {"source": "event manager", "time": None}
    if times:
        return {"source": "notice", "time": next(iter(times))}
    return {"source": "venue", "time": default_time}


CASES[33] = (case_33, [
    ("Friday override", dict(event="F1", notices=[["F1", "18:00", True]], default_time="19:00"),
     dict(source="notice", time="18:00")),
    ("Conflicting notices", dict(event="F1", notices=[["F1", "18:00", True], ["F1", "17:00", True]], default_time="19:00"),
     dict(source="event manager", time=None)),
    ("Only draft matches", dict(event="S1", notices=[["F1", "18:00", True], ["S1", "17:00", False]], default_time="19:00"),
     dict(source="venue", time="19:00")),
])


def case_34(event, updates, saved_version):
    """Resolve out-of-order updates and quarantine conflicting latest scores."""
    relevant = [[rev, goal] for key, rev, goal in updates if key == event]
    if not relevant:
        return {"action": "withhold"}
    latest = max(rev for rev, goal in relevant)
    outcomes = {goal for rev, goal in relevant if rev == latest}
    if len(outcomes) != 1 or latest < saved_version:
        return {"action": "withhold"}
    return {"action": "refresh" if latest != saved_version else "keep",
            "revision": latest, "goal": next(iter(outcomes))}


CASES[34] = (case_34, [
    ("Reversal followed by stale replay", dict(event="G7", updates=[["G7", 1, True], ["G7", 2, False], ["G7", 1, True]], saved_version=1),
     dict(action="refresh", revision=2, goal=False)),
    ("Contradictory revision", dict(event="G7", updates=[["G7", 2, True], ["G7", 2, False]], saved_version=1),
     dict(action="withhold")),
    ("Duplicate revision", dict(event="G7", updates=[["G7", 1, True], ["G7", 1, True]], saved_version=1),
     dict(action="keep", revision=1, goal=True)),
])
