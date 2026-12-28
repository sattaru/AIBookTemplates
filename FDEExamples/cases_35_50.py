# Author: Praveen Sattaru
"""Field decision exercises 35-50. All examples use fictional, local records."""
from statistics import median
from unicodedata import normalize


def case_35(rotor, required, photos, glare_limit):
    """Only count readable zones on this rotor at or below the glare limit."""
    seen = set()
    for serial, zone, glare_pct in photos:
        if serial == rotor and 0 <= glare_pct <= glare_limit:
            seen.add(zone)
    gaps = sorted(set(required) - seen)
    return {"action": "grade" if required and not gaps else "retake", "missing": gaps}


def case_36(parents, reserved, baseline_misses, trial_misses, extra_alerts):
    """Screen provenance before comparing misses on one held-out batch."""
    overlap = sorted(set(parents).intersection(reserved))
    if not parents or not reserved or overlap:
        action = "quarantine"
    elif trial_misses < baseline_misses and extra_alerts <= 2:
        action = "extend trial"
    else:
        action = "hold"
    return {"action": action, "leaked_lots": overlap}


def case_37(round_id, expected, photos):
    """Distinguish a missed stop from a stop needing a readable replacement."""
    current = {asset for visit, asset, ok in photos if visit == round_id}
    good = {asset for visit, asset, ok in photos if visit == round_id and ok}
    return {"missed": sorted(set(expected) - current),
            "retake": sorted((current - good).intersection(expected))}


def case_38(loads, frames):
    """Track identifiers are unique only within one load. Flag orphan sightings."""
    tracks = {load: set() for load in loads}
    unresolved = 0
    for load, track in frames:
        if load not in tracks or track is None:
            unresolved += 1
        else:
            tracks[load].add(track)
    return {"counts": {k: len(v) for k, v in tracks.items()}, "review": unresolved}


def case_39(arrival, window, service, shift_ends, return_minutes):
    """Crew must finish installation by closing and return before shifts end."""
    finish = max(arrival, window[0]) + service
    if len(shift_ends) != 2 or service <= 0 or return_minutes < 0:
        return {"decision": "check staffing or times"}
    if finish > window[1]:
        return {"decision": "misses window"}
    if finish + return_minutes > min(shift_ends):
        return {"decision": "crew overtime"}
    return {"decision": "fits", "finish": finish}


def case_40(base, holiday, offsets, holdout_errors):
    """Apply a seasonal correction only after beating the held-out absolute error."""
    if not holiday or len(offsets) < 3 or not holdout_errors:
        return {"cases": base, "reason": "baseline"}
    delta = median(offsets)
    if sum(abs(e - delta) for e in holdout_errors) >= sum(map(abs, holdout_errors)):
        return {"cases": base, "reason": "no improvement"}
    return {"cases": max(0, round(base + delta)), "reason": "holiday"}


def case_41(displays, slots):
    """Rank by expected recovered cents minus recount cost. Ignore expired signals."""
    scores = {}
    for item, chance_pct, value_cents, cost_cents, fresh in displays:
        net = chance_pct * value_cents - 100 * cost_cents
        if fresh and 0 <= chance_pct <= 100 and net > 0:
            scores[item] = net
    ranked = sorted(scores, key=lambda key: (-scores[key], key))
    return {"recount": ranked[:max(slots, 0)], "ledger_changed": False}


def case_42(sold, early_sellout, afternoons):
    """Use remaining sales only on comparable days with continuous availability."""
    eligible = [units for units, stocked in afternoons if stocked and units >= 0]
    if not early_sellout:
        return {"observed": sold, "range": [sold, sold]}
    if len(eligible) < 3:
        return {"observed": sold, "range": [sold, None]}
    return {"observed": sold, "range": [sold + min(eligible), sold + max(eligible)]}


def case_43(workspace, sources, active_grants):
    """Check current workspace grants for every source, without disclosing file names."""
    allowed = set(active_grants.get(workspace, []))
    visible = bool(sources) and all(doc and doc in allowed for doc in sources)
    return {"display": visible, "action": "open" if visible else "withhold"}


def case_44(reporters, reference, verified_sender, message_id, processed, changed_address):
    """Never dispatch a corrected address directly from a proposed amendment."""
    if not reference or not verified_sender or reporters.get(reference) != verified_sender:
        action = "separate intake"
    elif not message_id:
        action = "verify message"
    elif message_id in processed:
        action = "ignore repeat"
    else:
        action = "resolve address" if changed_address else "propose update"
    return {"action": action}


def case_45(tasks):
    """Each pair contains writing minutes, review minutes and acceptance for A and B."""
    minutes = [0, 0]
    incomplete = [0, 0]
    for pair in tasks:
        for i, (write, review, accepted) in enumerate(pair):
            minutes[i] += write + review
            incomplete[i] += int(not accepted)
    if not tasks or any(incomplete):
        decision = "incomplete"
    elif minutes[0] == minutes[1]:
        decision = "tie"
    else:
        decision = "A" if minutes[0] < minutes[1] else "B"
    return {"minutes": minutes, "unfinished": incomplete, "decision": decision}


def case_46(head, findings, already_posted):
    """Deduplicate current advisories against each other and prior posts at this head."""
    def current(rows):
        return {(file, line, rule) for rev, file, line, rule in rows if rev == head}
    new = current(findings) - current(already_posted)
    return {"publish": [list(row) for row in sorted(new)],
            "stale": sum(row[0] != head for row in findings)}


def case_47(family, playbooks, selected, expected_pages, readable_pages, conflicts):
    """Require the confirmed parent agreement to govern every annex."""
    missing = sorted(set(expected_pages) - set(readable_pages))
    if not family or not selected or playbooks.get(family) != selected:
        action = "confirm playbook"
    elif missing or not expected_pages:
        action = "check packet"
    elif conflicts:
        action = "refer conflicts"
    else:
        action = "draft suggestions"
    return {"action": action, "missing": missing}


def case_48(motion, revision, votes):
    """Only a single consistent clerk-confirmed outcome resolves this amendment."""
    results = {outcome for key, rev, outcome, confirmed in votes
               if key == motion and rev == revision and confirmed}
    if len(results) > 1:
        return {"status": "clerk review"}
    if results and results <= {"passed", "failed", "deferred"}:
        return {"status": next(iter(results))}
    return {"status": "open"}


def case_49(pages, number, upload, defect, retries_left):
    """Preserve the entire prior submission if a retake fails."""
    saved = list(pages)
    if not 1 <= number <= len(saved):
        action = "verify page"
    elif upload and not defect:
        saved[number - 1] = upload
        action = "saved"
    elif retries_left <= 0:
        action = "offer staff review"
    else:
        action = {"glare": "turn away from window", "blur": "steady camera"}.get(
            defect, "retry upload")
    return {"pages": saved, "action": action}


def case_50(export_id, inspected_id, layers, terms):
    """Toy literal check on extracted layers. Never authorize publication automatically."""
    required = {"view", "body", "meta", "attachments"}
    def fold(text):
        return " ".join(normalize("NFKC", text).casefold().split())
    if not export_id or export_id != inspected_id:
        return {"action": "inspect new export"}
    if (not required.issubset(layers) or any(v is None for v in layers.values())
            or not terms or any(not fold(term) for term in terms)):
        return {"action": "incomplete inspection"}
    hits = sorted(k for k, v in layers.items() if any(fold(t) in fold(v) for t in terms))
    return {"action": "block" if hits else "independent review", "hits": hits}


CASES = {
    35: (case_35, [
        ("Complementary angles", dict(rotor="R1", required=["rim", "groove"],
            photos=[["R1", "rim", 2], ["R1", "groove", 3]], glare_limit=5),
            dict(action="grade", missing=[])),
        ("Wrong serial and glare", dict(rotor="R1", required=["groove"],
            photos=[["R2", "groove", 1], ["R1", "groove", 8]], glare_limit=5),
            dict(action="retake", missing=["groove"])),
        ("Exact glare limit", dict(rotor="R1", required=["rim"],
            photos=[["R1", "rim", 5]], glare_limit=5), dict(action="grade", missing=[])),
    ]),
    36: (case_36, [
        ("Fewer misses", dict(parents=["A"], reserved=["B"], baseline_misses=6,
            trial_misses=2, extra_alerts=1), dict(action="extend trial", leaked_lots=[])),
        ("Contaminated evaluation", dict(parents=["A", "B"], reserved=["B"],
            baseline_misses=5, trial_misses=0, extra_alerts=0),
            dict(action="quarantine", leaked_lots=["B"])),
        ("Equal misses", dict(parents=["A"], reserved=["B"], baseline_misses=2,
            trial_misses=2, extra_alerts=2), dict(action="hold", leaked_lots=[])),
    ]),
    37: (case_37, [
        ("Retake succeeded", dict(round_id=2, expected=["A"],
            photos=[[2, "A", False], [2, "A", True]]), dict(missed=[], retake=[])),
        ("Yesterday cannot fill gap", dict(round_id=2, expected=["A", "B"],
            photos=[[2, "A", False], [1, "B", True]]), dict(missed=["B"], retake=["A"])),
        ("Empty gallery", dict(round_id=2, expected=["A"], photos=[]),
            dict(missed=["A"], retake=[])),
    ]),
    38: (case_38, [
        ("One slow carpet", dict(loads=["L"], frames=[["L", 7], ["L", 7]]),
            dict(counts={"L": 1}, review=0)),
        ("Lost identity", dict(loads=["L"], frames=[["L", None], ["X", 3]]),
            dict(counts={"L": 0}, review=2)),
        ("Track reused across loads", dict(loads=["A", "B"], frames=[["A", 0], ["B", 0]]),
            dict(counts={"A": 1, "B": 1}, review=0)),
    ]),
    39: (case_39, [
        ("Wait for appointment", dict(arrival=850, window=[860, 920], service=30,
            shift_ends=[930, 960], return_minutes=20), dict(decision="fits", finish=890)),
        ("Second shift ends early", dict(arrival=885, window=[860, 960], service=30,
            shift_ends=[960, 920], return_minutes=10), dict(decision="crew overtime")),
        ("Exact return cutoff", dict(arrival=885, window=[860, 915], service=30,
            shift_ends=[960, 925], return_minutes=10), dict(decision="fits", finish=915)),
    ]),
    40: (case_40, [
        ("Holiday spike", dict(base=80, holiday=True, offsets=[60, 70, 220],
            holdout_errors=[65, 75]), dict(cases=150, reason="holiday")),
        ("Weak evidence", dict(base=80, holiday=True, offsets=[70],
            holdout_errors=[70]), dict(cases=80, reason="baseline")),
        ("No gain on holdout", dict(base=80, holiday=True, offsets=[20, 20, 20],
            holdout_errors=[10]), dict(cases=80, reason="no improvement")),
    ]),
    41: (case_41, [
        ("One slot", dict(displays=[["pears", 60, 1000, 100, True],
            ["figs", 80, 500, 100, True]], slots=1), dict(recount=["pears"], ledger_changed=False)),
        ("Stale pear count", dict(displays=[["pears", 90, 1000, 0, False]], slots=1),
            dict(recount=[], ledger_changed=False)),
        ("Break-even labor", dict(displays=[["figs", 50, 200, 100, True]], slots=2),
            dict(recount=[], ledger_changed=False)),
    ]),
    42: (case_42, [
        ("Rye sold by noon", dict(sold=50, early_sellout=True,
            afternoons=[[8, True], [16, True], [10, True]]), dict(observed=50, range=[58, 66])),
        ("Another peer ran out", dict(sold=50, early_sellout=True,
            afternoons=[[8, True], [1, False], [10, True]]), dict(observed=50, range=[50, None])),
        ("Final loaf at closing", dict(sold=50, early_sellout=False, afternoons=[]),
            dict(observed=50, range=[50, 50])),
    ]),
    43: (case_43, [
        ("All memos permitted", dict(workspace="policy", sources=["A", "B"],
            active_grants={"policy": ["A", "B"]}), dict(display=True, action="open")),
        ("Transferred analyst", dict(workspace="sales", sources=["A", "B"],
            active_grants={"policy": ["B"], "sales": ["A"]}), dict(display=False, action="withhold")),
        ("Missing provenance", dict(workspace="sales", sources=[], active_grants={}),
            dict(display=False, action="withhold")),
    ]),
    44: (case_44, [
        ("Street correction", dict(reporters={"C7": "R2"}, reference="C7", verified_sender="R2",
            message_id="M2", processed=["M1"], changed_address=True), dict(action="resolve address")),
        ("Neighbor report", dict(reporters={"C7": "R2"}, reference="C7", verified_sender="R3",
            message_id="M3", processed=[], changed_address=False), dict(action="separate intake")),
        ("Repeated voicemail", dict(reporters={"C7": "R2"}, reference="C7", verified_sender="R2",
            message_id="M2", processed=["M2"], changed_address=True), dict(action="ignore repeat")),
    ]),
    45: (case_45, [
        ("Reviewer repairs", dict(tasks=[[[12, 40, True], [25, 6, True]]]),
            dict(minutes=[52, 31], unfinished=[0, 0], decision="B")),
        ("Abandoned ticket", dict(tasks=[[[3, 1, False], [18, 4, True]]]),
            dict(minutes=[4, 22], unfinished=[1, 0], decision="incomplete")),
        ("Equal human effort", dict(tasks=[[[7, 3, True], [9, 1, True]]]),
            dict(minutes=[10, 10], unfinished=[0, 0], decision="tie")),
    ]),
    46: (case_46, [
        ("Duplicate reviewers", dict(head=2, findings=[[2, "a.py", 8, "name"],
            [2, "a.py", 8, "name"]], already_posted=[]),
            dict(publish=[["a.py", 8, "name"]], stale=0)),
        ("Old revision", dict(head=2, findings=[[1, "a.py", 8, "name"]],
            already_posted=[]), dict(publish=[], stale=1)),
        ("Already posted", dict(head=2, findings=[[2, "a.py", 8, "name"]],
            already_posted=[[2, "a.py", 8, "name"]]), dict(publish=[], stale=0)),
    ]),
    47: (case_47, [
        ("Complete packet", dict(family="vendor", playbooks={"vendor": "M3"}, selected="M3",
            expected_pages=[1, 2], readable_pages=[2, 1], conflicts=[]),
            dict(action="draft suggestions", missing=[])),
        ("Annex override", dict(family="vendor", playbooks={"vendor": "M3"}, selected="N1",
            expected_pages=[1], readable_pages=[1], conflicts=[]),
            dict(action="confirm playbook", missing=[])),
        ("Last page absent", dict(family="vendor", playbooks={"vendor": "M3"}, selected="M3",
            expected_pages=[1, 2], readable_pages=[1], conflicts=[]),
            dict(action="check packet", missing=[2])),
    ]),
    48: (case_48, [
        ("Recorded vote", dict(motion="M1", revision=2, votes=[["M1", 2, "passed", True]]),
            dict(status="passed")),
        ("Wrong revision", dict(motion="M1", revision=2,
            votes=[["M1", 1, "passed", True], ["M1", 2, "passed", False]]), dict(status="open")),
        ("Conflicting records", dict(motion="M1", revision=2,
            votes=[["M1", 2, "passed", True], ["M1", 2, "deferred", True]]),
            dict(status="clerk review")),
    ]),
    49: (case_49, [
        ("Replace middle page", dict(pages=["A", "B", "C"], number=2, upload="D",
            defect="", retries_left=1), dict(pages=["A", "D", "C"], action="saved")),
        ("Window reflection", dict(pages=["A", "B"], number=2, upload="C",
            defect="glare", retries_left=1), dict(pages=["A", "B"], action="turn away from window")),
        ("No retakes left", dict(pages=["A"], number=1, upload=None, defect="blur", retries_left=0),
            dict(pages=["A"], action="offer staff review")),
    ]),
    50: (case_50, [
        ("Clean extracted layers", dict(export_id="F2", inspected_id="F2",
            layers=dict(view="***", body="", meta="", attachments=""), terms=["Zorin"]),
            dict(action="independent review", hits=[])),
        ("Name survives in metadata", dict(export_id="F2", inspected_id="F2",
            layers=dict(view="***", body="", meta="ZORIN", attachments=""), terms=["Zorin"]),
            dict(action="block", hits=["meta"])),
        ("Re-export after check", dict(export_id="F3", inspected_id="F2",
            layers=dict(view="***", body="", meta="", attachments=""), terms=["Zorin"]),
            dict(action="inspect new export")),
    ]),
}
