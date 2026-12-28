"""Business decision exercises 01 through 17. Author: Praveen Sattaru.

These pure simulations use local snapshots, explicit clocks and integer money.
The caller supplies trusted records. No exercise writes to an external system.
"""
from datetime import datetime, timedelta


def case_01(bin_id, cutoff, events):
    """Use minutes from shift start. Ignore completion events learned later."""
    known = [(at, state) for location, at, seen, state in events
             if location == bin_id and at <= cutoff and seen <= cutoff]
    last = max((at for at, _ in known), default=None)
    states = {s for at, s in known if at == last}
    state = next(iter(states)) if len(states) == 1 else "check with lead"
    return {"status": state, "event_minute": last}


def case_02(lots, rules):
    """Count sealed cases by pack revision and quarantine unknown lots."""
    total, held = 0, []
    for lot, revision, cases in lots:
        boxes, units = rules.get(revision, [0, 0])
        if min(boxes, units, cases) <= 0:
            held.append(lot)
        else:
            total += boxes * units * cases
    return {"pieces": total, "held_lots": held}


def case_03(model, firmware, topic, pack_age_days, manuals):
    """A 30-day offline lease expires at the start of day 30."""
    matches = [page for m, f, t, page in manuals
               if [m, f, t] == [model, firmware, topic]]
    if not 0 <= pack_age_days < 30:
        return {"action": "refresh pack"}
    if len(matches) != 1:
        return {"action": "service desk"}
    return {"action": "display", "page": matches[0]}


def case_04(sources, initial_access, final_access):
    """Suppress the whole draft if any supporting record is unavailable."""
    if initial_access is None or final_access is None or not sources:
        return {"action": "hold", "citations": []}
    safe = set(initial_access).intersection(final_access)
    if not set(sources).issubset(safe):
        return {"action": "rebuild", "citations": []}
    return {"action": "send", "citations": sorted(set(sources))}


def case_05(day, cached_version, policy):
    """Resolve an ISO calendar date against effective versions."""
    effective = max((d for d in policy if d <= day), default=None)
    if effective is None:
        return {"action": "ask manager"}
    version, days = policy[effective]
    return {"action": "reuse" if cached_version == version else "regenerate",
            "version": version, "exchange_days": days}


def case_06(language, intents, confidence, supported):
    """Only route a single supported intent in a tested language."""
    queues = {"card": "fare desk", "bag": "lost property"}
    if language not in supported or len(intents) != 1 or not .85 <= confidence <= 1:
        return {"queue": "review"}
    return {"queue": queues.get(intents[0], "review")}


def case_07(pages, page_count, declared):
    """Require each numbered page once and check carried subtotals."""
    ordered = sorted(pages, key=lambda row: row[0])
    if page_count < 1 or [p for p, _ in ordered] != list(range(1, page_count + 1)):
        return {"status": "hold pages"}
    count = 0
    for page, rows in ordered:
        for kind, n in rows:
            if kind == "item" and n > 0:
                count += n
            elif kind != "carry" or n != count:
                return {"status": "check row", "page": page}
    return {"status": "pass" if count == declared else "hold total", "pieces": count}


def case_08(metric, calendar, receipts, returns, prior):
    """Quoted sales and prior comparison use the same calendar and currency."""
    if metric not in ("gross", "net") or calendar not in ("fiscal", "civil"):
        return {"action": "clarify"}
    current = receipts - returns if metric == "net" else receipts
    growth = round(100 * (current - prior) / prior, 2) if prior > 0 else None
    return {"sales": current, "growth_percent": growth, "calendar": calendar}


def case_09(reference, taps, poll_second, records):
    """Handle repeated taps for one exchange and delayed operator visibility."""
    submitted = any(0 <= t <= poll_second for t in taps)
    if not submitted:
        return {"submissions": 0, "status": "idle"}
    visible = {ticket for key, second, ticket in records
               if key == reference and second <= poll_second}
    if len(visible) == 1:
        return {"submissions": 1, "status": "issued", "ticket": next(iter(visible))}
    return {"submissions": 1, "status": "investigate" if visible else "pending"}


def case_10(approved, proposed, expiry, commit):
    """Compare the entire quote and require ISO timestamps with offsets."""
    end, now = map(datetime.fromisoformat, [expiry, commit])
    if end.tzinfo is None or now.tzinfo is None:
        return {"action": "check clock"}
    if now >= end:
        return {"action": "renew approval"}
    if not approved or approved != proposed:
        return {"action": "review terms"}
    return {"action": "place order"}


def case_11(account, requests, eligible_outages):
    """One courtesy credit per outage across channels, in cents."""
    credited, denied = [], []
    for outage, channel in requests:
        if outage not in eligible_outages:
            denied.append(channel)
        elif outage not in credited:
            credited.append(outage)
    return {"account": account, "outages": credited, "cents": 1200 * len(credited),
            "denied_channels": denied}


def case_12(identity_revision, approvals, training_complete, insurance_days_left):
    """Keep training while reopening identity-dependent checks."""
    pending = [key for key in ("tax", "insurance")
               if not identity_revision or approvals.get(key) != identity_revision]
    if insurance_days_left <= 0 and "insurance" not in pending:
        pending.append("insurance")
    if not training_complete:
        pending.append("training")
    return {"ready": not pending, "repeat": pending}


def case_13(intent, shipment, permissions, confirmed):
    """Choose the smallest authorized action after checking the parcel state."""
    if intent == "locate" and "read" in permissions:
        return {"tool": "track"}
    if intent in ("move", "redeliver") and shipment == "open" and intent in permissions:
        return {"tool": intent if confirmed else "ask confirmation"}
    return {"tool": "review"}


def case_14(london_time, occurrences, partial):
    """Use supplied calendar offsets in minutes for each individual date."""
    slots, clashes = [], []
    for day, london, new_york, busy in occurrences:
        local = datetime.fromisoformat(day + "T" + london_time)
        remote = local + timedelta(minutes=new_york - london)
        (clashes if busy else slots).append(remote.isoformat(timespec="minutes"))
    return {"reserved": slots if partial or not clashes else [], "conflicts": clashes}


def case_15(rows):
    """Only undo a field if both its revision and written value still match."""
    restored, skipped = {}, []
    for sku, old, written, batch_rev, current, current_rev in rows:
        if current_rev == batch_rev and current == written:
            restored[sku] = {"size": old, "revision": current_rev + 1}
        else:
            skipped.append(sku)
    return {"patches": restored, "skipped": skipped}


def case_16(owner, generation, acceptances, reply_token):
    """Simulate ordered claims and reject replies from older ownership epochs."""
    for name, token in acceptances:
        if owner == "queue" and token == generation and name not in ("", "bot", "queue"):
            owner, generation = name, generation + 1
    return {"owner": owner, "generation": generation,
            "send_bot_reply": owner == "bot" and generation == reply_token}


def case_17(orders, workers, reserved, seconds, batch_jobs):
    """Deduplicate order and artwork pairs. Each render needs ten seconds."""
    if not 0 <= reserved <= workers or min(seconds, batch_jobs) < 0:
        return {"action": "check capacity"}
    live = len({(order, art) for order, art in orders})
    rounds = seconds // 10
    bulk = min(batch_jobs, (workers - reserved) * rounds)
    served = min(live, workers * rounds - bulk)
    return {"served": served, "waiting": live - served, "bulk": bulk,
            "duplicates": len(orders) - live}


def _suite(fn, defaults, *scenarios):
    """Keep each scenario independent even when it shares a fixture."""
    from copy import deepcopy
    return fn, [(name, deepcopy({**defaults, **changes}), expected)
                for name, changes, expected in scenarios]


CASES = {
    1: _suite(case_01, dict(bin_id="A7", cutoff=4,
                            events=[["A7", 1, 1, "requested"], ["A7", 3, 9, "done"],
                                    ["A8", 4, 4, "done"]]),
        ("Late scanner upload", {}, dict(status="requested", event_minute=1)),
        ("Unknown bin", dict(bin_id="B2"), dict(status="check with lead", event_minute=None)),
        ("Upload just arrived", dict(cutoff=9), dict(status="done", event_minute=3))),
    2: _suite(case_02, dict(rules={"A": [12, 10], "B": [8, 10]}),
        ("Mixed truck", dict(lots=[["L1","A",2],["L2","B",3]]), dict(pieces=480, held_lots=[])),
        ("Unrecognized label", dict(lots=[["L3","C",1]]), dict(pieces=0, held_lots=["L3"])),
        ("Zero case count", dict(lots=[["L4","B",0]]), dict(pieces=0, held_lots=["L4"]))),
    3: _suite(case_03, dict(model="P8", firmware=4, topic="alignment",
                            pack_age_days=7, manuals=[["P8",4,"alignment",17]]),
        ("Basement repair", {}, dict(action="display", page=17)),
        ("Firmware mismatch", dict(firmware=5), dict(action="service desk")),
        ("Lease ends today", dict(pack_age_days=30), dict(action="refresh pack"))),
    4: _suite(case_04, dict(sources=["terms","memo"], initial_access=["terms","memo"],
                            final_access=["memo","terms"]),
        ("Both records available", {}, dict(action="send", citations=["memo","terms"])),
        ("Permission service offline", dict(final_access=None), dict(action="hold", citations=[])),
        ("Memo revoked before reply", dict(final_access=["terms"]), dict(action="rebuild", citations=[]))),
    5: _suite(case_05, dict(day="2026-06-30", cached_version="A",
                            policy={"2026-06-01":["A",30], "2026-07-01":["B",14]}),
        ("Last June return", {}, dict(action="reuse", version="A", exchange_days=30)),
        ("No effective rule", dict(day="2026-05-01"), dict(action="ask manager")),
        ("July cutover", dict(day="2026-07-01"), dict(action="regenerate", version="B", exchange_days=14))),
    6: _suite(case_06, dict(language="es", supported=["en","es"], intents=["card"], confidence=.93),
        ("Spanish travel card", {}, dict(queue="fare desk")),
        ("Card and bag lost", dict(intents=["card","bag"]), dict(queue="review")),
        ("Threshold reached", dict(confidence=.85, intents=["bag"]), dict(queue="lost property"))),
    7: _suite(case_07, dict(page_count=2, declared=37,
                            pages=[[1,[["item",30]]],[2,[["carry",30],["item",7]]]]),
        ("Carried subtotal", {}, dict(status="pass", pieces=37)),
        ("Missing last scan", dict(pages=[[1,[["item",37]]]]), dict(status="hold pages")),
        ("One carton short", dict(declared=38), dict(status="hold total", pieces=37)),
        ("Bad carry", dict(pages=[[1,[["item",30]]],[2,[["carry",31]]]]), dict(status="check row", page=2))),
    8: _suite(case_08, dict(metric="net", calendar="fiscal", receipts=1200, returns=200, prior=800),
        ("Refund included", {}, dict(sales=1000, growth_percent=25.0, calendar="fiscal")),
        ("Ambiguous metric", dict(metric="sales"), dict(action="clarify")),
        ("New store", dict(prior=0), dict(sales=1000, growth_percent=None, calendar="fiscal"))),
    9: _suite(case_09, dict(reference="EX7", taps=[0,1], poll_second=31, records=[["EX7",30,"T9"]]),
        ("Two taps one seat", {}, dict(submissions=1, status="issued", ticket="T9")),
        ("Conflicting tickets", dict(records=[["EX7",30,"T9"],["EX7",31,"T8"]]),
         dict(submissions=1, status="investigate")),
        ("One second early", dict(poll_second=29), dict(submissions=1, status="pending")),
        ("Record visible", dict(poll_second=30), dict(submissions=1, status="issued", ticket="T9"))),
    10: _suite(case_10, dict(approved=["pump",1,800], proposed=["pump",1,800],
                             expiry="2026-06-03T09:00+00:00", commit="2026-06-03T08:59+00:00"),
        ("Approved purchase", {}, dict(action="place order")),
        ("Substitute costs more", dict(proposed=["pump",1,825]), dict(action="review terms")),
        ("Expiry in another zone", dict(commit="2026-06-03T10:00+01:00"), dict(action="renew approval"))),
    11: _suite(case_11, dict(account="A", eligible_outages=[7,8]),
        ("Two distinct outages", dict(requests=[[7,"chat"],[8,"phone"]]),
         dict(account="A", outages=[7,8], cents=2400, denied_channels=[])),
        ("Unverified outage", dict(requests=[[9,"chat"]]),
         dict(account="A", outages=[], cents=0, denied_channels=["chat"])),
        ("Same entitlement twice", dict(requests=[[7,"chat"],[7,"phone"]]),
         dict(account="A", outages=[7], cents=1200, denied_channels=[]))),
    12: _suite(case_12, dict(identity_revision=3, approvals={"tax":3,"insurance":3},
                             training_complete=True, insurance_days_left=30),
        ("Current evidence", {}, dict(ready=True, repeat=[])),
        ("Legal identity changed", dict(identity_revision=4), dict(ready=False, repeat=["tax","insurance"])),
        ("Coverage expires today", dict(insurance_days_left=0), dict(ready=False, repeat=["insurance"]))),
    13: _suite(case_13, dict(intent="move", shipment="open", permissions=["read","move"], confirmed=True),
        ("Confirmed change", {}, dict(tool="move")),
        ("Already delivered", dict(shipment="delivered"), dict(tool="review")),
        ("Consent still missing", dict(confirmed=False), dict(tool="ask confirmation")),
        ("Tracking only", dict(intent="locate"), dict(tool="track"))),
    14: _suite(case_14, dict(london_time="10:00", partial=False,
                             occurrences=[["2026-03-03",0,-300,False],["2026-03-10",0,-240,True]]),
        ("Partial series approved", dict(partial=True),
         dict(reserved=["2026-03-03T05:00"], conflicts=["2026-03-10T06:00"])),
        ("Entire series required", {}, dict(reserved=[], conflicts=["2026-03-10T06:00"])),
        ("Previous calendar day", dict(london_time="00:00", occurrences=[["2026-03-03",0,-300,False]]),
         dict(reserved=["2026-03-02T19:00"], conflicts=[]))),
    15: _suite(case_15, {},
        ("Untouched size", dict(rows=[["A","S","M",2,"M",2]]),
         dict(patches={"A":{"size":"S","revision":3}}, skipped=[])),
        ("Editor changed label", dict(rows=[["B","S","M",2,"XL",3]]), dict(patches={}, skipped=["B"])),
        ("Same value new revision", dict(rows=[["C","S","M",2,"M",3]]), dict(patches={}, skipped=["C"]))),
    16: _suite(case_16, dict(owner="queue", generation=5, acceptances=[["Ana",5]], reply_token=4),
        ("Named pickup", {}, dict(owner="Ana", generation=6, send_bot_reply=False)),
        ("Stale claim", dict(acceptances=[["Ana",4]]), dict(owner="queue", generation=5, send_bot_reply=False)),
        ("Simultaneous claims", dict(acceptances=[["Ana",5],["Ben",5]]),
         dict(owner="Ana", generation=6, send_bot_reply=False)),
        ("Bot still owns case", dict(owner="bot", reply_token=5, acceptances=[]),
         dict(owner="bot", generation=5, send_bot_reply=True))),
    17: _suite(case_17, dict(orders=[["A",1],["A",1],["B",1],["B",2]], workers=3,
                             reserved=2, seconds=20, batch_jobs=10),
        ("Refresh and new artwork", {}, dict(served=3, waiting=0, bulk=2, duplicates=1)),
        ("Overallocated pool", dict(reserved=4), dict(action="check capacity")),
        ("One render cycle", dict(seconds=10), dict(served=2, waiting=1, bulk=1, duplicates=1))),
}
