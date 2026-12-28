# Industry and logistics

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 35 · Catch glare before grading a rotor

A shiny band crosses the same groove in every photograph from station B. Inspectors flag the pictures as unreadable, yet a classifier keeps assigning low defect scores. A quality lead needs to separate poor photography from evidence about the metal.

[Industry context · Atlas Copco](https://case-studies.ai/case-studies/production-and-quality/PQ-096-rotor-defect-detection-atlas-copco/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Rotor views"]
    N1["Zone mapper"]
    N2["Coverage check"]
    N3["Review overlay"]
    N4["Surface map"]
    N5["Quality lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The mapper projects each camera view onto named surface zones. A coverage check excludes saturated regions and sends incomplete sets to the quality lead. For complete sets, an overlay links model findings to original pixels.

### Run the decision

[Original sample](recipe_35.py) · [Expanded function case_35](cases_35_50.py#L7)

Only count readable zones on this rotor at or below the glare limit.

```sh
python FDEExamples/lab.py run 35
python FDEExamples/lab.py run 35 --case 2
python FDEExamples/lab.py show 35 --case 2 --save trial35.json
python FDEExamples/lab.py run 35 --input trial35.json
python FDEExamples/test_labs.py -k test_recipe_35
```

### Scenarios and expected results

- Case 1 · Complementary angles → `{"action": "grade", "missing": []}`
- Case 2 · Wrong serial and glare → `{"action": "retake", "missing": ["groove"]}`
- Case 3 · Exact glare limit → `{"action": "grade", "missing": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "rotor": "R1",
  "required": [
    "rim",
    "groove"
  ],
  "photos": [
    [
      "R1",
      "rim",
      2
    ],
    [
      "R1",
      "groove",
      3
    ]
  ],
  "glare_limit": 5
}
```

</details>

### Pilot checklist

**Ask** · Which groove must be visible for a valid grade? Does the bright band move when the camera angle changes?

**Simpler alternative** · Use a fixed lighting jig and a brightness threshold first. Try a vision model if curved surfaces produce irregular reflections that the threshold misses.

**Measure the cost** · Inspection time falls. Count manual rechecks under different lighting and the cost of defects that reach assembly.

**Security and operations** · Reject obscured regions before assigning any defect score.

**Before rollout** · Count unreadable sets that reach grading per hundred inspector-confirmed unreadable sets. Track extra review minutes separately for each station.

**Recovery** · Hide the model overlay and restore the original image queue. Have quality leads revisit every set from the affected camera interval.

**Consultant observation** · Give unreadable images their own queue. A low score on an obscured surface cannot clear the part.

---

## 36 · Test a synthetic defect library

A supplier delivers thousands of artificial blemishes for a coating model. Every artificial defect has a faint border. A model could learn the border and score beautifully on another generated batch while missing the real marks that matter to inspectors.

[Industry context · Bosch](https://case-studies.ai/case-studies/production-and-quality/PQ-059-ai-visual-inspection-synthetic-images-bosch/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Image manifest"]
    N1["Lineage audit"]
    N2["Lot separation"]
    N3["Trial report"]
    N4["Generation log"]
    N5["Dataset curator"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The audit traces generated crops back to their source lots. A separation check blocks overlap with the real evaluation set. The curator resolves unknown origins before the trial report compares predictions.

### Run the decision

[Original sample](recipe_36.py) · [Expanded function case_36](cases_35_50.py#L17)

Screen provenance before comparing misses on one held-out batch.

```sh
python FDEExamples/lab.py run 36
python FDEExamples/lab.py run 36 --case 2
python FDEExamples/lab.py show 36 --case 2 --save trial36.json
python FDEExamples/lab.py run 36 --input trial36.json
python FDEExamples/test_labs.py -k test_recipe_36
```

### Scenarios and expected results

- Case 1 · Fewer misses → `{"action": "extend trial", "leaked_lots": []}`
- Case 2 · Contaminated evaluation → `{"action": "quarantine", "leaked_lots": ["B"]}`
- Case 3 · Equal misses → `{"action": "hold", "leaked_lots": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "parents": [
    "A"
  ],
  "reserved": [
    "B"
  ],
  "baseline_misses": 6,
  "trial_misses": 2,
  "extra_alerts": 1
}
```

</details>

### Pilot checklist

**Ask** · Which coating lots have never entered training? Can inspectors spot generated images from their edges alone?

**Simpler alternative** · Start with a catalog of real examples and inspector review. Add generated training data only if it improves detection on untouched real lots without overwhelming reviewers.

**Measure the cost** · Training data becomes cheaper. Measure the real inspection hours needed to verify that synthetic defects represent actual faults.

**Security and operations** · Add synthetic borders to clean images and measure false alarms.

**Before rollout** · Report additional genuine defects found per hundred real defects at the same false alarm budget. Publish sample counts for each family.

**Recovery** · Withdraw the augmented dataset version. Restore the baseline model and isolate suspect image families until the curator reconstructs their ancestry.

**Consultant observation** · Judge a synthetic library by what the model learns on real material. Keep the test lots separate from the generator.

---

## 37 · Find gaps in inspection rounds

The daily report says a robot completed its route. A planner opens the gallery and discovers three photographs of one label and none of its neighbor. Counting photographs concealed the gap. The planner needs an exception list by asset.

[Industry context · GlobalFoundries](https://case-studies.ai/case-studies/production-and-quality/PQ-067-robot-fab-inspections-globalfoundries/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Round gallery"]
    N1["Asset matcher"]
    N2["Round audit"]
    N3["Coverage ledger"]
    N4["Asset register"]
    N5["Round supervisor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The matcher links photographs to assets on a dated route manifest. The audit checks round identity and readability before filling a coverage ledger. Unknown labels and missing observations go to a supervisor.

### Run the decision

[Original sample](recipe_37.py) · [Expanded function case_37](cases_35_50.py#L29)

Distinguish a missed stop from a stop needing a readable replacement.

```sh
python FDEExamples/lab.py run 37
python FDEExamples/lab.py run 37 --case 2
python FDEExamples/lab.py show 37 --case 2 --save trial37.json
python FDEExamples/lab.py run 37 --input trial37.json
python FDEExamples/test_labs.py -k test_recipe_37
```

### Scenarios and expected results

- Case 1 · Retake succeeded → `{"missed": [], "retake": []}`
- Case 2 · Yesterday cannot fill gap → `{"missed": ["B"], "retake": ["A"]}`
- Case 3 · Empty gallery → `{"missed": ["A"], "retake": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "round_id": 2,
  "expected": [
    "A"
  ],
  "photos": [
    [
      2,
      "A",
      false
    ],
    [
      2,
      "A",
      true
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Who owns the list of assets due this round? What makes a label photograph acceptable evidence?

**Simpler alternative** · Use barcode scans and a checklist where tags are accessible. Try visual recognition when worn labels require costly manual transcription and uncertain reads can be reviewed.

**Measure the cost** · A digital checklist closes sooner. Count second visits to uncovered areas and the shift lead’s time checking incomplete rounds.

**Security and operations** · Match unique readable identifiers against a versioned route manifest.

**Before rollout** · Measure confirmed readable assets divided by expected assets per round. Audit a sample of matches for mistaken identity each week.

**Recovery** · Suspend automated coverage reports. Restore the supervisor checklist and preserve incomplete ledgers for manual reconciliation with the original gallery.

**Consultant observation** · One photograph can document an asset. Ten photographs of that asset still leave its neighbor unchecked.

---

## 38 · Count waste events across frames

A monthly materials report counts forty sightings of a rolled carpet. The recording shows one carpet barely moving across a conveyor. The environmental analyst wants to compare incoming loads without giving slow objects extra weight in the report.

[Industry context · Enfinium](https://case-studies.ai/case-studies/production-and-quality/PQ-141-efw-contaminant-detection-enfinium/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Recorded frames"]
    N1["Track grouper"]
    N2["Identity check"]
    N3["Event register"]
    N4["Load manifest"]
    N5["Waste analyst"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The grouper links recorded detections to loads and candidate tracks. An identity check flags overlaps or gaps for analyst review. The register keeps a representative frame and pointers to every observation in each event.

### Run the decision

[Original sample](recipe_38.py) · [Expanded function case_38](cases_35_50.py#L37)

Track identifiers are unique only within one load. Flag orphan sightings.

```sh
python FDEExamples/lab.py run 38
python FDEExamples/lab.py run 38 --case 2
python FDEExamples/lab.py show 38 --case 2 --save trial38.json
python FDEExamples/lab.py run 38 --input trial38.json
python FDEExamples/test_labs.py -k test_recipe_38
```

### Scenarios and expected results

- Case 1 · One slow carpet → `{"counts": {"L": 1}, "review": 0}`
- Case 2 · Lost identity → `{"counts": {"L": 0}, "review": 2}`
- Case 3 · Track reused across loads → `{"counts": {"A": 1, "B": 1}, "review": 0}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "loads": [
    "L"
  ],
  "frames": [
    [
      "L",
      7
    ],
    [
      "L",
      7
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · What counts as one item when a carpet unfolds? Where do loads start and end in the footage?

**Simpler alternative** · Use a beam counter for separated items. Try visual tracking when overlapping objects defeat the beam and reviewers can inspect disputed crossings.

**Measure the cost** · Cameras automate counting. Time how long analysts spend merging repeated sightings of the same waste item.

**Security and operations** · Replay occlusions and check whether one carpet acquires multiple identities.

**Before rollout** · Compare absolute count error per load against analyst annotations. Report missed objects and duplicate counts separately because they can cancel each other.

**Recovery** · Withdraw the affected aggregate report. Return to manual clip sampling and retain the original frames and disputed track assignments for recounting.

**Consultant observation** · Replay a slow item and one that disappears behind another. Check for both duplicate counts and accidental merges.

---

## 39 · Protect a two-person delivery slot

A dispatcher sees a chance to save twelve miles by adding a sofa delivery to an existing route. The van has space, but the second crew member finishes early. The dispatcher needs to know which promise the insertion would break.

[Industry context · ArrowXL](https://case-studies.ai/case-studies/supply-chain-and-logistics/SC-110-two-person-delivery-route-planning-arrowxl/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Delivery request"]
    N1["Route simulator"]
    N2["Crew and time"]
    N3["Draft itinerary"]
    N4["Crew calendar"]
    N5["Dispatcher"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The simulator combines a request with current crew calendars and downstream appointments. The gate checks the entire proposed visit interval for both people. Dispatchers receive a draft itinerary or the precise conflict.

### Run the decision

[Original sample](recipe_39.py) · [Expanded function case_39](cases_35_50.py#L49)

Crew must finish installation by closing and return before shifts end.

```sh
python FDEExamples/lab.py run 39
python FDEExamples/lab.py run 39 --case 2
python FDEExamples/lab.py show 39 --case 2 --save trial39.json
python FDEExamples/lab.py run 39 --input trial39.json
python FDEExamples/test_labs.py -k test_recipe_39
```

### Scenarios and expected results

- Case 1 · Wait for appointment → `{"decision": "fits", "finish": 890}`
- Case 2 · Second shift ends early → `{"decision": "crew overtime"}`
- Case 3 · Exact return cutoff → `{"decision": "fits", "finish": 915}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "arrival": 850,
  "window": [
    860,
    920
  ],
  "service": 30,
  "shift_ends": [
    930,
    960
  ],
  "return_minutes": 20
}
```

</details>

### Pilot checklist

**Ask** · When must the second worker leave? Does the promised window cover arrival or completed installation?

**Simpler alternative** · Use calendar rules and a route solver for known service times. Predict durations only when variable jobs regularly overrun and observed times support calibration.

**Measure the cost** · Dispatch fills more slots. Measure crew overtime and customer waiting when the second worker is unavailable.

**Security and operations** · Reject infeasible insertions before scoring mileage savings.

**Before rollout** · Track miles per completed paired delivery alongside missed windows and planner edits. Compare routes with similar stop density and visit duration.

**Recovery** · Disable suggested insertions and restore the last dispatcher-approved route. Reconcile pending appointment changes before sending any revised schedule to crews.

**Consultant observation** · Show the dispatcher the broken commitment and exact time. Rank mileage only among routes that honor every constraint.

---

## 40 · Isolate holiday demand spikes

A warehouse normally ships eighty cases of flour on Fridays. Before a holiday it ships twice that amount, while shipments of other staples barely change. A planner wants to adjust exceptional dates without disturbing reliable forecasts for ordinary weeks.

[Industry context · Lidl](https://case-studies.ai/case-studies/supply-chain-and-logistics/SC-126-warehouse-demand-forecasting-lidl/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Base forecast"]
    N1["Event matcher"]
    N2["Evidence floor"]
    N3["Adjusted cases"]
    N4["Holiday calendar"]
    N5["Demand planner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The matcher looks up regional events relative to the shipping date. The evidence check requires comparable historical observations. Planners receive the original estimate beside adjusted cases and a reason whenever the adjustment is withheld.

### Run the decision

[Original sample](recipe_40.py) · [Expanded function case_40](cases_35_50.py#L61)

Apply a seasonal correction only after beating the held-out absolute error.

```sh
python FDEExamples/lab.py run 40
python FDEExamples/lab.py run 40 --case 2
python FDEExamples/lab.py show 40 --case 2 --save trial40.json
python FDEExamples/lab.py run 40 --input trial40.json
python FDEExamples/test_labs.py -k test_recipe_40
```

### Scenarios and expected results

- Case 1 · Holiday spike → `{"cases": 150, "reason": "holiday"}`
- Case 2 · Weak evidence → `{"cases": 80, "reason": "baseline"}`
- Case 3 · No gain on holdout → `{"cases": 80, "reason": "no improvement"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "base": 80,
  "holiday": true,
  "offsets": [
    60,
    70,
    220
  ],
  "holdout_errors": [
    65,
    75
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which holidays change flour orders? Were the extra cases shipped early because the warehouse closed the next day?

**Simpler alternative** · Use a dated adjustment table for stable patterns. Try a forecasting model when product and regional effects vary enough to beat the table on unseen holidays.

**Measure the cost** · Forecasting saves planner time. Check whether overtime shifts and unsold holiday stock rise at individual stores.

**Security and operations** · Backtest holiday adjustments separately from ordinary weekday forecasts.

**Before rollout** · Compare absolute case error on held-out holiday dates against the base forecast. Check unchanged estimates on ordinary weeks as a regression test.

**Recovery** · Remove the event adjustment and republish original forecasts for open planning periods. Review any orders planners already changed using the adjusted figures.

**Consultant observation** · Test the exceptional days and ordinary days separately. An average can hide damage to a reliable weekday forecast.

---

## 41 · Prioritize a stock recount

A store ledger shows twenty kilos of pears, yet shoppers have bought none since lunch. An unrecorded disposal could explain the discrepancy. So could a quiet afternoon. The store manager has time to check only five displays before ordering.

[Industry context · Bünting](https://case-studies.ai/case-studies/supply-chain-and-logistics/SC-160-ai-inventory-accuracy-bunting/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Stock snapshots"]
    N1["Mismatch ranker"]
    N2["Freshness check"]
    N3["Recount queue"]
    N4["Sales history"]
    N5["Store manager"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The ranker combines stock balances with unusual sales gaps and expected demand. A freshness check filters stale transactions. Managers investigate missing feeds and receive a short recount queue for displays with reliable evidence.

### Run the decision

[Original sample](recipe_41.py) · [Expanded function case_41](cases_35_50.py#L71)

Rank by expected recovered cents minus recount cost. Ignore expired signals.

```sh
python FDEExamples/lab.py run 41
python FDEExamples/lab.py run 41 --case 2
python FDEExamples/lab.py show 41 --case 2 --save trial41.json
python FDEExamples/lab.py run 41 --input trial41.json
python FDEExamples/test_labs.py -k test_recipe_41
```

### Scenarios and expected results

- Case 1 · One slot → `{"recount": ["pears"], "ledger_changed": false}`
- Case 2 · Stale pear count → `{"recount": [], "ledger_changed": false}`
- Case 3 · Break-even labor → `{"recount": [], "ledger_changed": false}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "displays": [
    [
      "pears",
      60,
      1000,
      100,
      true
    ],
    [
      "figs",
      80,
      500,
      100,
      true
    ]
  ],
  "slots": 1
}
```

</details>

### Pilot checklist

**Ask** · How many displays can staff inspect before ordering? When did the last disposal reach the ledger?

**Simpler alternative** · Flag stocked items with no recent sales. Try learned ranking when staff cannot clear the list and past recounts reveal which alerts recover the most value.

**Measure the cost** · Inventory teams count fewer shelves. Compare emergency searches by store staff and abandoned purchases for uncounted items.

**Security and operations** · Keep suggested recounts separate from authorized inventory adjustments.

**Before rollout** · Measure confirmed discrepancies per staff hour and estimated misses from random checks. Compare with the same stores using their previous recount schedule.

**Recovery** · Turn off ranked requests and resume normal counts. Reconcile outstanding tickets with the store manager before staff repeat a completed check.

**Consultant observation** · Track discrepancies found per five checks. Occasionally sample low-ranked items to discover what the queue leaves out.

---

## 42 · Recover a bakery sellout signal

Two bakeries sell fifty rye loaves each. One runs out before lunch and the other sells its final loaf at closing. A model trained on daily totals gives both shops identical evidence for tomorrow's order.

[Industry context · Fischer S.A.](https://case-studies.ai/case-studies/supply-chain-and-logistics/SC-071-bakery-store-order-forecasting-fischer/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Hourly sales"]
    N1["Peer day finder"]
    N2["Availability test"]
    N3["Demand range"]
    N4["Shelf timeline"]
    N5["Bakery manager"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The finder aligns hourly sales with shelf availability and retrieves comparable trading days. The test checks whether peers had stock throughout the missing interval. Managers see estimated demand beside recorded sales or an unresolved gap.

### Run the decision

[Original sample](recipe_42.py) · [Expanded function case_42](cases_35_50.py#L82)

Use remaining sales only on comparable days with continuous availability.

```sh
python FDEExamples/lab.py run 42
python FDEExamples/lab.py run 42 --case 2
python FDEExamples/lab.py show 42 --case 2 --save trial42.json
python FDEExamples/lab.py run 42 --input trial42.json
python FDEExamples/test_labs.py -k test_recipe_42
```

### Scenarios and expected results

- Case 1 · Rye sold by noon → `{"observed": 50, "range": [58, 66]}`
- Case 2 · Another peer ran out → `{"observed": 50, "range": [50, null]}`
- Case 3 · Final loaf at closing → `{"observed": 50, "range": [50, 50]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "sold": 50,
  "early_sellout": true,
  "afternoons": [
    [
      8,
      true
    ],
    [
      16,
      true
    ],
    [
      10,
      true
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · When was the last rye loaf available? Which comparable days stayed stocked through closing?

**Simpler alternative** · Start with a range from stocked weekdays. Try a model when weather, holidays and substitutions make comparable days scarce and extra waste can be measured.

**Measure the cost** · A bakery throws away less. Record how early shelves empty and how many customers leave without bread.

**Security and operations** · Mark early sellouts as lower bounds in training records.

**Before rollout** · Track how often hidden totals fall inside the estimated range and its average width. Monitor leftover loaves per store after ordering changes.

**Recovery** · Remove inferred sales from the planning display. Restore recorded totals with visible sellout flags and return quantity decisions to the bakery manager.

**Consultant observation** · Keep observed sales and estimated missed demand in separate columns. Let the baker see the uncertainty before ordering.

---
