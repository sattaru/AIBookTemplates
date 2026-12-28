# Discovery and data

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 01 · Scope a warehouse pilot

A fulfillment center wants an AI assistant to speed up picking. During a night shift you watch a picker spend eleven minutes chasing a carton that the system says is in an empty bin. The supervisor suspects that shift handoffs, missing stock and delayed replenishment all contribute to the same queue.

```mermaid
flowchart LR
    N0["Empty bin scan"]
    N1["Event joiner"]
    N2["Evidence check"]
    N3["Picker suggestion"]
    N4["Stock movement log"]
    N5["Shift lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The scanner emits a bin identifier and timestamp. A joiner reconstructs the stock position at that instant. The evidence check passes recent, consistent events to the suggestion screen and routes conflicting records to the shift lead.

### Run the decision

[Original sample](recipe_01.py) · [Expanded function case_01](cases_01_17.py#L9)

Use minutes from shift start. Ignore completion events learned later.

```sh
python FDEExamples/lab.py run 1
python FDEExamples/lab.py run 1 --case 2
python FDEExamples/lab.py show 1 --case 2 --save trial01.json
python FDEExamples/lab.py run 1 --input trial01.json
python FDEExamples/test_labs.py -k test_recipe_01
```

### Scenarios and expected results

- Case 1 · Late scanner upload → `{"status": "requested", "event_minute": 1}`
- Case 2 · Unknown bin → `{"status": "check with lead", "event_minute": null}`
- Case 3 · Upload just arrived → `{"status": "done", "event_minute": 3}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "bin_id": "A7",
  "cutoff": 4,
  "events": [
    [
      "A7",
      1,
      1,
      "requested"
    ],
    [
      "A7",
      3,
      9,
      "done"
    ],
    [
      "A8",
      4,
      4,
      "done"
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which bin sent the last picker back empty? Who could have resolved that exception during the night shift?

**Simpler alternative** · Add a missing-stock button and assign a shift lead. Consider AI when free-text handoff notes contain useful clues that the button cannot capture.

**Measure the cost** · A warehouse manager saves reporting time. Do pickers now spend longer logging exceptions? Compare recording minutes per completed order.

**Security and operations** · Compare replenishment timestamps with scanner updates for each disputed bin.

**Before rollout** · Across 100 incidents per group, require a two-minute drop in median recovery time with no increase in incomplete orders or replenishment minutes per incident.

**Recovery** · Disable suggestions at the aisle flag, keep scanning intact and reconcile unresolved incident identifiers with the lead before restoring the display.

**Consultant observation** · Count minutes lost per failed pick before trying to make every pick faster.

---

## 02 · Reconcile stock across pack sizes

A distributor buys fasteners by the case, stores them by the box and sells individual pieces. After a supplier changes the number of boxes in a case, the receiving screen suddenly shows a surplus. Both old and new cases are still arriving on the same truck.

```mermaid
flowchart LR
    N0["Receipt line"]
    N1["Unit converter"]
    N2["Lot match"]
    N3["Stock proposal"]
    N4["Packaging registry"]
    N5["Receiving clerk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The converter follows the packaging revision recorded on the lot and saves each multiplication alongside the proposed base quantity. The gate checks that exactly one revision applies and sends missing or overlapping matches to receiving.

### Run the decision

[Original sample](recipe_02.py) · [Expanded function case_02](cases_01_17.py#L19)

Count sealed cases by pack revision and quarantine unknown lots.

```sh
python FDEExamples/lab.py run 2
python FDEExamples/lab.py run 2 --case 2
python FDEExamples/lab.py show 2 --case 2 --save trial02.json
python FDEExamples/lab.py run 2 --input trial02.json
python FDEExamples/test_labs.py -k test_recipe_02
```

### Scenarios and expected results

- Case 1 · Mixed truck → `{"pieces": 480, "held_lots": []}`
- Case 2 · Unrecognized label → `{"pieces": 0, "held_lots": ["L3"]}`
- Case 3 · Zero case count → `{"pieces": 0, "held_lots": ["L4"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "rules": {
    "A": [
      12,
      10
    ],
    "B": [
      8,
      10
    ]
  },
  "lots": [
    [
      "L1",
      "A",
      2
    ],
    [
      "L2",
      "B",
      3
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which mark distinguishes the two cases? When did receiving first count the new packaging?

**Simpler alternative** · Print a revision barcode and maintain a conversion table. AI can help read inconsistent supplier labels when barcodes are unavailable, subject to confirmation.

**Measure the cost** · Purchasing skips manual conversions. Count warehouse recounts and supplier calls per corrected carton before claiming a saving.

**Security and operations** · Key conversion factors by supplier, item and packaging revision.

**Before rollout** · Require exact agreement on 50 manually counted mixed receipts and a review task for every seeded unmapped lot before accepting conversion proposals.

**Recovery** · Freeze the affected mappings, preserve original scans and have the clerk issue linked corrections for any stock movements already posted using a bad factor.

**Consultant observation** · Keep the unit, revision and quantity together through every conversion.

---

## 03 · Take manuals into a dead zone

A repair team services label printers in basement depots with unreliable connectivity. Technicians carry screenshots from several generations of printer manuals. Two models share a product name but use different alignment menus. Searching by product name alone routinely brings up the wrong screen when a technician needs a settings reference.

```mermaid
flowchart LR
    N0["Model code scan"]
    N1["Local page search"]
    N2["Revision check"]
    N3["Manual page"]
    N4["Device manual pack"]
    N5["Service desk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

A model scan narrows local search to approved pages in a downloaded pack. The check compares the model, firmware range and pack age with the service assignment. Failed checks create a queued question for the service desk.

### Run the decision

[Original sample](recipe_03.py) · [Expanded function case_03](cases_01_17.py#L31)

A 30-day offline lease expires at the start of day 30.

```sh
python FDEExamples/lab.py run 3
python FDEExamples/lab.py run 3 --case 2
python FDEExamples/lab.py show 3 --case 2 --save trial03.json
python FDEExamples/lab.py run 3 --input trial03.json
python FDEExamples/test_labs.py -k test_recipe_03
```

### Scenarios and expected results

- Case 1 · Basement repair → `{"action": "display", "page": 17}`
- Case 2 · Firmware mismatch → `{"action": "service desk"}`
- Case 3 · Lease ends today → `{"action": "refresh pack"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "model": "P8",
  "firmware": 4,
  "topic": "alignment",
  "pack_age_days": 7,
  "manuals": [
    [
      "P8",
      4,
      "alignment",
      17
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which code on the printer identifies its generation? Where does the technician last have reliable reception?

**Simpler alternative** · Cache model-specific bookmarks first. Test local language search if technicians describe the same fault in many ways and bookmarks consistently fail.

**Measure the cost** · A field technician gets a quick answer. Track the time supervisors spend replacing stale offline manuals and the trips needed to redo work.

**Security and operations** · Match cached instructions to printer model suffix and firmware.

**Before rollout** · On 40 offline lookups, require the correct page in the first three results for 38 cases and no pages from an incompatible model.

**Recovery** · Return to the previous approved pack if still valid. If both packs have expired, disable search and retain pending requests for synchronization.

**Consultant observation** · Run the acceptance test where the network disappears, using a device the technician actually carries.

---

## 04 · Respect access in enterprise search

A support manager wants one search box for account notes, service bulletins and internal pricing exceptions. A new regional lead can see the account summary but cannot open the pricing folder. Even a suggested result title could disclose a negotiation that the account team has kept private.

```mermaid
flowchart LR
    N0["Staff question"]
    N1["Scoped retrieval"]
    N2["Access recheck"]
    N3["Cited response"]
    N4["Document catalog"]
    N5["Access steward"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

Retrieval intersects the caller's allowed document set with catalog matches before sending excerpts to the model. The delivery gate rechecks every contributing document. When access is uncertain, the steward receives a restricted diagnostic and the caller sees a generic response.

### Run the decision

[Original sample](recipe_04.py) · [Expanded function case_04](cases_01_17.py#L42)

Suppress the whole draft if any supporting record is unavailable.

```sh
python FDEExamples/lab.py run 4
python FDEExamples/lab.py run 4 --case 2
python FDEExamples/lab.py show 4 --case 2 --save trial04.json
python FDEExamples/lab.py run 4 --input trial04.json
python FDEExamples/test_labs.py -k test_recipe_04
```

### Scenarios and expected results

- Case 1 · Both records available → `{"action": "send", "citations": ["memo", "terms"]}`
- Case 2 · Permission service offline → `{"action": "hold", "citations": []}`
- Case 3 · Memo revoked before reply → `{"action": "rebuild", "citations": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "sources": [
    "terms",
    "memo"
  ],
  "initial_access": [
    "terms",
    "memo"
  ],
  "final_access": [
    "memo",
    "terms"
  ]
}
```

</details>

### Pilot checklist

**Ask** · Can a restricted title appear in autocomplete? How quickly must a role change remove access?

**Simpler alternative** · Start with permission-aware folder search. Add semantic retrieval only if authorized users miss relevant material because they use different terminology.

**Measure the cost** · Searchers save minutes. Include permission reviews by document owners and the wait for legitimate access.

**Security and operations** · Recheck document permissions before returning titles, snippets or cached answers.

**Before rollout** · Block release if any restricted detail appears in 100 paired access tests. On permitted questions, require a correct citation in at least 95 cases out of 100.

**Recovery** · Turn off generated responses for the affected collection, invalidate derived answers and direct staff to the source system's permission-checked search.

**Consultant observation** · A title can reveal a secret even when the document will never open.

---

## 05 · Retire a policy everywhere

The returns team changes the exchange window before a holiday weekend. The web page updates instantly, but a support assistant still quotes the old policy from an indexed passage. A saved conversation can also bring the outdated answer back into the next exchange with a customer.

```mermaid
flowchart LR
    N0["Policy question"]
    N1["Passage search"]
    N2["Validity check"]
    N3["Current guidance"]
    N4["Policy index"]
    N5["Policy owner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

Search collects candidate passages and their version identifiers from the index. The gate checks every contributing version against the live registry for the applicable order date and region. Conflicting effective dates go to the policy owner.

### Run the decision

[Original sample](recipe_05.py) · [Expanded function case_05](cases_01_17.py#L52)

Resolve an ISO calendar date against effective versions.

```sh
python FDEExamples/lab.py run 5
python FDEExamples/lab.py run 5 --case 2
python FDEExamples/lab.py show 5 --case 2 --save trial05.json
python FDEExamples/lab.py run 5 --input trial05.json
python FDEExamples/test_labs.py -k test_recipe_05
```

### Scenarios and expected results

- Case 1 · Last June return → `{"action": "reuse", "version": "A", "exchange_days": 30}`
- Case 2 · No effective rule → `{"action": "ask manager"}`
- Case 3 · July cutover → `{"action": "regenerate", "version": "B", "exchange_days": 14}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "day": "2026-06-30",
  "cached_version": "A",
  "policy": {
    "2026-06-01": [
      "A",
      30
    ],
    "2026-07-01": [
      "B",
      14
    ]
  }
}
```

</details>

### Pilot checklist

**Ask** · Who sets the exact policy change time? What happens to a conversation that began yesterday?

**Simpler alternative** · Display the current rule from a dated table. AI earns its place when customers describe complex situations that require matching several policy clauses.

**Measure the cost** · Policy editors update one source. Check how many obsolete copies branch staff still have to locate and remove.

**Security and operations** · Validate cited versions against the active registry before each reply.

**Before rollout** · Require zero ineligible citations across the effective-date test matrix. Track minutes from withdrawal to the last remaining derivative and alert above 30 minutes.

**Recovery** · Suspend automatic guidance for the affected region. Leave withdrawn revisions blocked and route orders to human review until the owner confirms coverage.

**Consultant observation** · Retire the old answer wherever it can reappear, including conversation history.

---

## 06 · Route multilingual support tickets

A transit operator receives lost-property reports in several languages. A message about a forgotten travel card goes to the luggage team because the customer mentions a suitcase in the same sentence. Each transfer delays a response and forces the caller to explain the loss again.

```mermaid
flowchart LR
    N0["Customer message"]
    N1["Intent classifier"]
    N2["Route threshold"]
    N3["Assigned queue"]
    N4["Labeled examples"]
    N5["Bilingual triage"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The classifier compares the message with reviewed examples and returns candidate queues with scores. The routing gate applies thresholds set for each language and queue. Ambiguous cases go to bilingual triage alongside the original wording.

### Run the decision

[Original sample](recipe_06.py) · [Expanded function case_06](cases_01_17.py#L62)

Only route a single supported intent in a tested language.

```sh
python FDEExamples/lab.py run 6
python FDEExamples/lab.py run 6 --case 2
python FDEExamples/lab.py show 6 --case 2 --save trial06.json
python FDEExamples/lab.py run 6 --input trial06.json
python FDEExamples/test_labs.py -k test_recipe_06
```

### Scenarios and expected results

- Case 1 · Spanish travel card → `{"queue": "fare desk"}`
- Case 2 · Card and bag lost → `{"queue": "review"}`
- Case 3 · Threshold reached → `{"queue": "lost property"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "language": "es",
  "supported": [
    "en",
    "es"
  ],
  "intents": [
    "card"
  ],
  "confidence": 0.93
}
```

</details>

### Pilot checklist

**Ask** · Which team can replace a travel card? Which languages show the most transfers between desks?

**Simpler alternative** · Offer a short list of lost items in each language. Consider AI for long messages that mention several belongings or mix languages.

**Measure the cost** · The routing desk moves faster. Time the customer’s repeated explanation and the bilingual agent’s translation work separately.

**Security and operations** · Preserve the original message alongside translations and routing decisions.

**Before rollout** · For each launch language, require at least 95 correct assignments per 100 automatically routed tickets. Report the share sent to triage alongside accuracy.

**Recovery** · Disable automatic assignment for the affected language and return unaccepted tickets to bilingual triage with their original arrival timestamps intact.

**Consultant observation** · Ask reviewers to identify the requested action before judging the translation.

---

## 07 · Read a freight manifest twice

A freight depot receives delivery manifests as photographs, scans and exported PDFs. A clerk keys item counts into a dispatch system. On multipage manifests, repeated column headers and a carried subtotal can look like fresh shipments. A single duplicated subtotal can trigger a request for a second truck.

```mermaid
flowchart LR
    N0["Manifest file"]
    N1["Row extractor"]
    N2["Totals check"]
    N3["Dispatch draft"]
    N4["Layout examples"]
    N5["Freight clerk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The extractor uses supplier examples to locate shipment rows and their page coordinates. The gate compares line totals against the declared shipment count while excluding carried balances. The clerk receives any mismatch with highlighted source rows.

### Run the decision

[Original sample](recipe_07.py) · [Expanded function case_07](cases_01_17.py#L70)

Require each numbered page once and check carried subtotals.

```sh
python FDEExamples/lab.py run 7
python FDEExamples/lab.py run 7 --case 2
python FDEExamples/lab.py show 7 --case 2 --save trial07.json
python FDEExamples/lab.py run 7 --input trial07.json
python FDEExamples/test_labs.py -k test_recipe_07
```

### Scenarios and expected results

- Case 1 · Carried subtotal → `{"status": "pass", "pieces": 37}`
- Case 2 · Missing last scan → `{"status": "hold pages"}`
- Case 3 · One carton short → `{"status": "hold total", "pieces": 37}`
- Case 4 · Bad carry → `{"status": "check row", "page": 2}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "page_count": 2,
  "declared": 37,
  "pages": [
    [
      1,
      [
        [
          "item",
          30
        ]
      ]
    ],
    [
      2,
      [
        [
          "carry",
          30
        ],
        [
          "item",
          7
        ]
      ]
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · How does this supplier mark carried totals? Who can halt dispatch when counts disagree?

**Simpler alternative** · Request a structured export and add arithmetic checks. Use AI extraction when photographed pages vary too much for fixed templates.

**Measure the cost** · The freight clerk skips typing. Does the receiving crew have to reopen sealed loads to resolve a misread count?

**Security and operations** · Retain page coordinates for each quantity entering the shipment sum.

**Before rollout** · On 200 labeled manifests, require zero autoaccepted quantity errors. Track the share requiring review by supplier and median clerk minutes per reviewed manifest.

**Recovery** · Stop automatic draft acceptance, retain uploaded files and hand the clerk a list of unconfirmed manifests ordered by scheduled departure time.

**Consultant observation** · Preserve row locations so a clerk can explain exactly why the truck count changed.

---

## 08 · Answer sales questions consistently

Two district managers ask which stores improved last week. One means gross receipts and the other means sales after returns. Their dashboards use different calendars, and both managers expect the assistant to remember their local reporting convention. A fluent answer can put incompatible figures on the same slide.

```mermaid
flowchart LR
    N0["Manager question"]
    N1["Metric resolver"]
    N2["Plan validator"]
    N3["Sales result"]
    N4["Metric catalog"]
    N5["Sales analyst"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The resolver maps everyday wording to a catalog entry, reporting period and store group. The validator checks scope and supported combinations before a read-only query runs. Unsupported requests go to an analyst with the proposed interpretation.

### Run the decision

[Original sample](recipe_08.py) · [Expanded function case_08](cases_01_17.py#L85)

Quoted sales and prior comparison use the same calendar and currency.

```sh
python FDEExamples/lab.py run 8
python FDEExamples/lab.py run 8 --case 2
python FDEExamples/lab.py show 8 --case 2 --save trial08.json
python FDEExamples/lab.py run 8 --input trial08.json
python FDEExamples/test_labs.py -k test_recipe_08
```

### Scenarios and expected results

- Case 1 · Refund included → `{"sales": 1000, "growth_percent": 25.0, "calendar": "fiscal"}`
- Case 2 · Ambiguous metric → `{"action": "clarify"}`
- Case 3 · New store → `{"sales": 1000, "growth_percent": null, "calendar": "fiscal"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "metric": "net",
  "calendar": "fiscal",
  "receipts": 1200,
  "returns": 200,
  "prior": 800
}
```

</details>

### Pilot checklist

**Ask** · Do returns count on purchase day or refund day? Which date closes the district’s week?

**Simpler alternative** · Offer named reports with visible date filters. Add AI when users need help translating varied questions into approved report choices.

**Measure the cost** · Sales gets an instant answer. Record how often finance has to correct the quote or explain a disputed figure.

**Security and operations** · Bind each generated query to a versioned metric definition.

**Before rollout** · Require exact matches for 60 reference calculations and a clarification for every ambiguous test question. Count requests escalated because the catalog lacks a measure.

**Recovery** · Disable the affected metric version and link managers to the approved dashboard. Preserve disputed plan identifiers and snapshots for analyst review.

**Consultant observation** · Put the metric name and reporting dates beside every number that might travel into a presentation.

---
