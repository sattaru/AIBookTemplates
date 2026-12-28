# Retail and customer service

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 25 · Find the right aisle in the right store

A shopper scans a shelf sign in store 18. Their app still remembers store 12. Both sell the same tap, but the aisle numbers differ. Which location can the assistant trust?

[Industry context · The Home Depot](https://case-studies.ai/case-studies/customer-engagement/CE-217-store-ai-shopping-assistant-home-depot/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Shelf scan"]
    N1["Store check"]
    N2["SKU lookup"]
    N3["Aisle card"]
    N4["Store map"]
    N5["Floor lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

Resolve the store before searching for the product. A mismatch opens a store picker. Once the shopper confirms, fetch the aisle and display the store name beside it.

### Run the decision

[Original sample](recipe_25.py) · [Expanded function case_25](cases_18_34.py#L156)

Treat the saved branch as a preference. A scan from a different branch requires confirmation before it can change the search scope.

```sh
python FDEExamples/lab.py run 25
python FDEExamples/lab.py run 25 --case 2
python FDEExamples/lab.py show 25 --case 2 --save trial25.json
python FDEExamples/lab.py run 25 --input trial25.json
python FDEExamples/test_labs.py -k test_recipe_25
```

### Scenarios and expected results

- Case 1 · Confirmed branch → `{"action": "show aisle", "store": "18", "aisle": 7}`
- Case 2 · Old branch response → `{"action": "discard response"}`
- Case 3 · Product removed → `{"action": "ask staff"}`
- Case 4 · Scan conflicts → `{"action": "confirm store"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "saved_store": "18",
  "scanned_store": "18",
  "response_store": "18",
  "sku": "tap",
  "maps": {
    "18": {
      "tap": 7
    }
  }
}
```

</details>

### Pilot checklist

**Ask** · Whose device selected the saved store? What should happen if a scan conflicts with it?

**Simpler alternative** · Start with a branch selector and exact product lookup. Add AI if everyday terms like faucet frequently miss products listed as taps.

**Measure the cost** · The shopper gets directions instantly. Who walks to the wrong aisle? Track wasted trips and floor staff time per successful find.

**Security and operations** · Bind each response to the confirmed branch and request generation.

**Before rollout** · In 100 simulated store changes, allow zero directions from the previous store. Count unresolved trips separately.

**Recovery** · Hide directions, retain product search and send shoppers to the service desk until maps reconcile.

**Consultant observation** · Confirm location before searching. Discard answers that belong to a previous location.

---

## 26 · Stop a caller from bouncing between desks

A caller asks about a rental return. The rental desk is busy and sends the call back to the assistant. The assistant hears the same question and tries the same desk again.

[Industry context · The Home Depot](https://case-studies.ai/case-studies/customer-engagement/CE-012-store-phone-voice-agents-home-depot/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Caller"]
    N1["Intent check"]
    N2["Route guard"]
    N3["Open desk"]
    N4["Duty roster"]
    N5["Shift lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

Keep attempted destinations on the call record. Check the current roster before transferring. A failed transfer returns control to the shift lead, who can arrange a callback with consent.

### Run the decision

[Original sample](recipe_26.py) · [Expanded function case_26](cases_18_34.py#L179)

Return the proposed next step. Production needs atomic transfer claims.

```sh
python FDEExamples/lab.py run 26
python FDEExamples/lab.py run 26 --case 2
python FDEExamples/lab.py show 26 --case 2 --save trial26.json
python FDEExamples/lab.py run 26 --input trial26.json
python FDEExamples/test_labs.py -k test_recipe_26
```

### Scenarios and expected results

- Case 1 · New rental call → `{"route": "rental", "claim": "c7"}`
- Case 2 · Desk closed → `{"route": "operator", "claim": null}`
- Case 3 · One transfer already used → `{"route": "operator", "claim": null}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "call_id": "c7",
  "requested": "rental",
  "staffed": [
    "rental"
  ],
  "transfer_log": [
    "c6"
  ]
}
```

</details>

### Pilot checklist

**Ask** · Does the phone system preserve a call identifier on return? Who answers when the rental desk is busy?

**Simpler alternative** · Keep a transfer counter and a staffed fallback. Try AI if callers struggle to choose among overlapping department names.

**Measure the cost** · A phone system answers sooner. Count time spent on hold after transfer and repeat explanations at the receiving desk.

**Security and operations** · Preserve the transfer count when telephony providers replace session identifiers.

**Before rollout** · Across 50 dropped-transfer simulations, no call enters an automated loop. Track abandoned calls alongside wait time.

**Recovery** · Restore staffed routing and drain pending callbacks using the existing call identifiers.

**Consultant observation** · A transfer succeeds when someone takes responsibility for the call.

---

## 27 · Price a week of suggested meals

A shopper has $30 for three dinners. The recipe engine prices the handful of spinach in each dish by weight. At checkout the shopper must buy a whole bag, and two recipes list that bag separately.

[Industry context · Tesco](https://case-studies.ai/case-studies/customer-engagement/CE-130-meal-planning-shopping-assistant-tesco/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Meal shortlist"]
    N1["Quantity merger"]
    N2["Spending cap"]
    N3["Basket preview"]
    N4["Local pack sizes"]
    N5["Grocery editor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The merger groups compatible ingredients across recipes and reads local pack sizes. The calculator rounds up once per ingredient. Missing units go to the editor while complete baskets receive a price.

### Run the decision

[Original sample](recipe_27.py) · [Expanded function case_27](cases_18_34.py#L196)

Let the model suggest meals. Give a basket calculator responsibility for the total and show leftover quantities before the shopper accepts the plan.

```sh
python FDEExamples/lab.py run 27
python FDEExamples/lab.py run 27 --case 2
python FDEExamples/lab.py show 27 --case 2 --save trial27.json
python FDEExamples/lab.py run 27 --input trial27.json
python FDEExamples/test_labs.py -k test_recipe_27
```

### Scenarios and expected results

- Case 1 · Shared spinach → `{"packs": 1, "leftover_g": 20, "total_cents": 3000, "within_budget": true}`
- Case 2 · One gram over → `{"packs": 2, "leftover_g": 299, "total_cents": 3400, "within_budget": false}`
- Case 3 · Exact pack → `{"packs": 1, "leftover_g": 0, "total_cents": 3000, "within_budget": true}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "portions_g": [
    120,
    160
  ],
  "pack_g": 300,
  "pack_cents": 400,
  "other_cents": 2600,
  "budget_cents": 3000
}
```

</details>

### Pilot checklist

**Ask** · Which ingredients can be shared across dinners? Does the budget cover every package purchased today?

**Simpler alternative** · Use a package calculator for fixed menus. Add AI when substitutions must accommodate many preferences while preserving the basket limit.

**Measure the cost** · Meal planning takes seconds. Compare checkout substitutions, unused ingredients and the household’s total spend for the same meals.

**Security and operations** · Normalize ingredient units before combining quantities and rounding package counts.

**Before rollout** · Count previews that exceed the shopper's cap at checkout per hundred accepted plans. Track missing ingredient lines alongside price errors.

**Recovery** · Hide basket totals and preserve the recipe list. Send failed product mappings to the grocery editor before enabling estimates again.

**Consultant observation** · Round after combining quantities. Show both the amount used and the amount purchased.

---

## 28 · Keep a gift shortlist in budget

A customer asks for a blue scarf under $50. A search model returns a perfect match whose red variant costs $39. The blue version is $59. The product card displays the lowest family price.

[Industry context · Macy's](https://case-studies.ai/case-studies/customer-engagement/CE-140-conversational-shopping-assistant-macys/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Gift request"]
    N1["Variant lookup"]
    N2["Budget filter"]
    N3["Ranked choices"]
    N4["Variant catalog"]
    N5["Catalog steward"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The lookup expands each style into saleable variants. The filter applies color and price to the same row. Incomplete records enter a repair queue and eligible rows compete for display.

### Run the decision

[Original sample](recipe_28.py) · [Expanded function case_28](cases_18_34.py#L216)

Filter [SKU, color, price, available quantity] before sorting by price.

```sh
python FDEExamples/lab.py run 28
python FDEExamples/lab.py run 28 --case 2
python FDEExamples/lab.py show 28 --case 2 --save trial28.json
python FDEExamples/lab.py run 28 --input trial28.json
python FDEExamples/test_labs.py -k test_recipe_28
```

### Scenarios and expected results

- Case 1 · Available blue scarves → `{"skus": ["B", "A"]}`
- Case 2 · Cheap variant unavailable → `{"skus": []}`
- Case 3 · Strict limit → `{"skus": []}`
- Case 4 · Inclusive limit → `{"skus": ["B"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "variants": [
    [
      "A",
      "blue",
      4500,
      2
    ],
    [
      "B",
      "blue",
      3900,
      1
    ]
  ],
  "color": "blue",
  "cap_cents": 5000,
  "inclusive": false
}
```

</details>

### Pilot checklist

**Ask** · Which color and size are mandatory? Is the spending limit strict or inclusive?

**Simpler alternative** · Filter available variants by price and color. Use AI to interpret subjective preferences such as suitable for a formal dinner.

**Measure the cost** · A shopper gets a shortlist faster. Count time spent filtering out items that exceed the budget after shipping.

**Security and operations** · Filter stock and price on the same variant before ranking.

**Before rollout** · Measure hard constraint violations per displayed variant and empty lists per request. Review both measures separately for strict and inclusive limits.

**Recovery** · Restore standard filtered search and remove generated cards. Save variant identifiers and recorded prices for catalog repair.

**Consultant observation** · Make every displayed price traceable to an option the customer can actually select.

---

## 29 · Check what a product photo can prove

An editor receives a draft for a ribbed sweater. It looks like wool in the photograph. The supplier record lists a synthetic blend. The phrase pure wool has already spread to the page title and search snippet.

[Industry context · Matalan](https://case-studies.ai/case-studies/process-automation/PA-109-product-description-generation-matalan/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Product draft"]
    N1["Claim extractor"]
    N2["Evidence rules"]
    N3["Editor preview"]
    N4["Supplier record"]
    N5["Copy lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The extractor identifies attributes in every text field. Rules compare restricted attributes with the current supplier record. The copy lead sees conflicting phrases alongside the source values.

### Run the decision

[Original sample](recipe_29.py) · [Expanded function case_29](cases_18_34.py#L234)

Build copy from evidence attached to individual claims. Require supplier records for composition and care, even when a visual model expresses high confidence.

```sh
python FDEExamples/lab.py run 29
python FDEExamples/lab.py run 29 --case 2
python FDEExamples/lab.py show 29 --case 2 --save trial29.json
python FDEExamples/lab.py run 29 --input trial29.json
python FDEExamples/test_labs.py -k test_recipe_29
```

### Scenarios and expected results

- Case 1 · Visible texture and verified material → `{"publish": true, "review": []}`
- Case 2 · Looks like wool → `{"publish": false, "review": ["material"]}`
- Case 3 · No care instructions → `{"publish": false, "review": ["care"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "claims": {
    "texture": "ribbed",
    "material": "acrylic"
  },
  "photo": {
    "texture": "ribbed"
  },
  "supplier": {
    "material": "acrylic"
  }
}
```

</details>

### Pilot checklist

**Ask** · Which fields can a photograph support? Who confirms fabric composition if the supplier record is missing?

**Simpler alternative** · Use approved fields for materials and care. Add visual AI for visible patterns when manual tagging delays publication.

**Measure the cost** · A seller drafts a listing quickly. Include the returns team’s time when a photo suggests an unsupported product feature.

**Security and operations** · Attach evidence identifiers to claims before generating titles and snippets.

**Before rollout** · Audit unsupported material claims per hundred listings across all fields. Record editor minutes per approved listing to expose hidden cleanup work.

**Recovery** · Withdraw affected drafts by supplier revision and restore the last verified descriptions. Route disputed attributes to the copy lead.

**Consultant observation** · Ask what would prove each claim. A convincing photograph cannot establish what is inside.

---

## 30 · Protect the label in a generated ad

A design team needs square and vertical ads for the same shampoo. The generated bathroom scene looks convincing. In the vertical crop the bottle carries the wrong language and the bottom of the label disappears.

[Industry context · Unilever](https://case-studies.ai/case-studies/customer-engagement/CE-097-ai-marketing-content-unilever/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Creative brief"]
    N1["Render selector"]
    N2["Placement check"]
    N3["Proof sheet"]
    N4["Asset registry"]
    N5["Brand designer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The selector retrieves an approved render for the market and size. The placement check compares transformed label bounds with the visible rectangle. Exceptions reach the designer before export.

### Run the decision

[Original sample](recipe_30.py) · [Expanded function case_30](cases_18_34.py#L253)

Both rectangles use left, top, right, bottom pixel coordinates.

```sh
python FDEExamples/lab.py run 30
python FDEExamples/lab.py run 30 --case 2
python FDEExamples/lab.py show 30 --case 2 --save trial30.json
python FDEExamples/lab.py run 30 --input trial30.json
python FDEExamples/test_labs.py -k test_recipe_30
```

### Scenarios and expected results

- Case 1 · Approved French artwork → `{"action": "approve placement"}`
- Case 2 · Wrong region → `{"action": "replace artwork"}`
- Case 3 · Bottom edge → `{"action": "approve placement"}`
- Case 4 · One pixel hidden → `{"action": "reposition"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "market": "FR",
  "artwork_market": "FR",
  "label_box": [
    20,
    40,
    550,
    880
  ],
  "safe_area": [
    0,
    0,
    600,
    900
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which region approved the bottle artwork? Where do platform controls cover the final ad?

**Simpler alternative** · Start with locked artwork and reusable backgrounds. Generate scenery when the campaign needs varied settings beyond the available library.

**Measure the cost** · Designers produce more variants. Measure label checks, rejected artwork and reprints per approved campaign.

**Security and operations** · Composite approved bottle artwork after generation and test visible label boundaries.

**Before rollout** · Track incorrect or clipped labels per exported format and record how many backgrounds the designer can reuse without another generation pass.

**Recovery** · Pause delivery of the affected asset revision. Replace scheduled variants with approved studio photography and regenerate the proof sheet.

**Consultant observation** · Review the image in its final placement with every overlay visible.

---

## 31 · Reconcile an ad proposal to its brief

A planner receives a draft that spends the client's full $10,000 budget on media. The agency fee appears in a footnote. The client specified that the cap covers everything and needs the plan this afternoon.

[Industry context · Disney](https://case-studies.ai/case-studies/process-automation/PA-056-ad-campaign-proposal-agent-disney/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Client brief"]
    N1["Plan builder"]
    N2["Cost reconciliation"]
    N3["Quote preview"]
    N4["Rate card"]
    N5["Media planner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The builder joins placement requests to dated rates. A reconciliation step adds mandatory fees and checks the total. Missing rates and conflicting budget terms return to the planner.

### Run the decision

[Original sample](recipe_31.py) · [Expanded function case_31](cases_18_34.py#L276)

Let the agent propose placements. Use a separate calculator to reconcile every cost against the signed brief and reserve the final quote for the planner.

```sh
python FDEExamples/lab.py run 31
python FDEExamples/lab.py run 31 --case 2
python FDEExamples/lab.py show 31 --case 2 --save trial31.json
python FDEExamples/lab.py run 31 --input trial31.json
python FDEExamples/test_labs.py -k test_recipe_31
```

### Scenarios and expected results

- Case 1 · Headroom → `{"action": "planner review", "balance_cents": 50000}`
- Case 2 · Fee outside brief → `{"action": "revise", "balance_cents": -50000}`
- Case 3 · All funds allocated → `{"action": "planner review", "balance_cents": 0}`
- Case 4 · Fee missing → `{"action": "verify costs"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "media_cents": [
    600000,
    300000
  ],
  "fee_cents": 50000,
  "cap_cents": 1000000
}
```

</details>

### Pilot checklist

**Ask** · Who pays the agency fee? Which signed revision defines the spending ceiling?

**Simpler alternative** · Use a cost worksheet for standard packages. Try AI to propose alternatives when the brief contains many competing audience priorities.

**Measure the cost** · Sales drafts a proposal quickly. Count corrections by the media team and credits owed for commitments that cannot be delivered.

**Security and operations** · Reject placements whose combined fees and media exceed the signed cap.

**Before rollout** · Compare planner minutes per approved proposal and count budget violations caught after approval. Separate cases requiring clarification of the original brief.

**Recovery** · Disable generated proposals and return planners to the rate workbook. Reconcile pending quotes against the last approved rate revision.

**Consultant observation** · Reserve committed costs before allocating discretionary money. Show the client what remains.

---

## 32 · Test whether a reminder sells tickets

A theater's most engaged segment buys tickets after almost every email. Some customers had already chosen a performance before the campaign began. Marketing needs to know which reminders justify another interruption.

[Industry context · Stage Entertainment](https://case-studies.ai/case-studies/customer-engagement/CE-162-behavioral-customer-segmentation-stage-entertainment/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Eligible audience"]
    N1["Group allocator"]
    N2["Send permission"]
    N3["Reminder queue"]
    N4["Campaign ledger"]
    N5["Campaign owner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The allocator records a stable assignment inside each segment. The permission check suppresses withdrawn recipients before dispatch. Conflicting assignments reach the campaign owner for investigation.

### Run the decision

[Original sample](recipe_32.py) · [Expanded function case_32](cases_18_34.py#L294)

Keep withdrawals in assigned denominators. Count each buyer once.

```sh
python FDEExamples/lab.py run 32
python FDEExamples/lab.py run 32 --case 2
python FDEExamples/lab.py show 32 --case 2 --save trial32.json
python FDEExamples/lab.py run 32 --input trial32.json
python FDEExamples/test_labs.py -k test_recipe_32
```

### Scenarios and expected results

- Case 1 · Withdrawal stays assigned → `{"lift_pp": 25.0, "suppress": [3]}`
- Case 2 · Overlapping cohorts → `{"action": "repair assignment"}`
- Case 3 · No extra buyers → `{"lift_pp": 0.0, "suppress": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "reminder": [
    1,
    2,
    3,
    4
  ],
  "holdout": [
    5,
    6,
    7,
    8
  ],
  "orders": [
    1,
    1,
    2,
    8
  ],
  "withdrawn": [
    3
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which customers already booked before assignment? Can a second campaign reach the comparison group?

**Simpler alternative** · Test one standard reminder first. Consider AI targeting once reliable experiments reveal meaningful differences in response across audiences.

**Measure the cost** · Marketing reports ticket purchases. Deduct the cost of messaging people who would have bought anyway using a comparison group.

**Security and operations** · Keep household assignments stable across repeated campaign imports.

**Before rollout** · Measure additional settled purchases per thousand assigned customers by segment. Track unsubscribes per thousand alongside the estimated effect and its confidence interval.

**Recovery** · Cancel unsent reminders and preserve original assignments for analysis. Resume the ordinary calendar only after checking for duplicate contacts.

**Consultant observation** · A sale after an email is easy to count. Estimate how many sales the email added.

---

## 33 · Resolve conflicting venue policies

A fan asks when doors open for Friday's concert. The venue page lists 7 p.m. A notice for Friday says 6 p.m. A search system gives the general page a higher relevance score because its wording matches the question.

[Industry context · Live Nation](https://case-studies.ai/case-studies/customer-engagement/CE-187-venue-fan-support-agent-live-nation/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Fan question"]
    N1["Event resolver"]
    N2["Policy precedence"]
    N3["Answer with source"]
    N4["Venue notices"]
    N5["Venue manager"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The resolver matches the ticket date and venue to a performance. A rule selects the most specific active notice. The manager sees collisions with both source records attached.

### Run the decision

[Original sample](recipe_33.py) · [Expanded function case_33](cases_18_34.py#L312)

Use the resolved performance identifier and approved notices only.

```sh
python FDEExamples/lab.py run 33
python FDEExamples/lab.py run 33 --case 2
python FDEExamples/lab.py show 33 --case 2 --save trial33.json
python FDEExamples/lab.py run 33 --input trial33.json
python FDEExamples/test_labs.py -k test_recipe_33
```

### Scenarios and expected results

- Case 1 · Friday override → `{"source": "notice", "time": "18:00"}`
- Case 2 · Conflicting notices → `{"source": "event manager", "time": null}`
- Case 3 · Only draft matches → `{"source": "venue", "time": "19:00"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "event": "F1",
  "notices": [
    [
      "F1",
      "18:00",
      true
    ]
  ],
  "default_time": "19:00"
}
```

</details>

### Pilot checklist

**Ask** · Does the notice name this performance? Who can settle conflicting notices of equal authority?

**Simpler alternative** · Use a dated event calendar with approved overrides. Add AI when visitors describe performances through nicknames or partial titles.

**Measure the cost** · The venue answers quickly. Do door staff spend longer explaining conflicting rules to people already in line?

**Security and operations** · Resolve venue and performance identifiers before ranking approved notices.

**Before rollout** · Measure correct answers against the manager's event sheet by topic. Count conflicting notices resolved before the first fan inquiry for each performance.

**Recovery** · Disable time answers for affected events and link directly to the venue bulletin. Clear cached responses after the manager reconciles conflicting notices.

**Consultant observation** · Resolve the exact event first. When approved sources disagree, name the person who can settle it.

---

## 34 · Correct a live match story

A goal triggers an excited match summary. A minute later the decision changes. The scoreboard updates while a personalized recap still describes the scorer as the hero. Refreshing the app brings the old paragraph back.

[Industry context · Bundesliga](https://case-studies.ai/case-studies/customer-engagement/CE-171-fan-app-ai-agent-bundesliga/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Match events"]
    N1["Revision reducer"]
    N2["Freshness check"]
    N3["Live story"]
    N4["Event ledger"]
    N5["Sports editor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The reducer selects the latest revision of each event. The freshness check compares paragraph dependencies with that state before display. Contradictory revisions reach the sports editor.

### Run the decision

[Original sample](recipe_34.py) · [Expanded function case_34](cases_18_34.py#L332)

Resolve out-of-order updates and quarantine conflicting latest scores.

```sh
python FDEExamples/lab.py run 34
python FDEExamples/lab.py run 34 --case 2
python FDEExamples/lab.py show 34 --case 2 --save trial34.json
python FDEExamples/lab.py run 34 --input trial34.json
python FDEExamples/test_labs.py -k test_recipe_34
```

### Scenarios and expected results

- Case 1 · Reversal followed by stale replay → `{"action": "refresh", "revision": 2, "goal": false}`
- Case 2 · Contradictory revision → `{"action": "withhold"}`
- Case 3 · Duplicate revision → `{"action": "keep", "revision": 1, "goal": true}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "event": "G7",
  "updates": [
    [
      "G7",
      1,
      true
    ],
    [
      "G7",
      2,
      false
    ],
    [
      "G7",
      1,
      true
    ]
  ],
  "saved_version": 1
}
```

</details>

### Pilot checklist

**Ask** · Which views reuse the scoring paragraph? How does a correction reach readers who saved a recap?

**Simpler alternative** · Publish a corrected event timeline from structured records. Use AI for narrative summaries when readers want different perspectives on the same match.

**Measure the cost** · Editors publish faster. Count corrections across feeds and the time subscribers spend following outdated scores.

**Security and operations** · Invalidate cached paragraphs tied to superseded scoring revisions.

**Before rollout** · Track seconds from accepted correction to removal of the last stale paragraph. Count score disagreements across active client views after each revision.

**Recovery** · Switch the match to a verified scoreboard and suppress generated stories. Replay the event ledger before restoring personalized coverage.

**Consultant observation** · Track each paragraph back to its evidence. Test corrections on an old saved view.

---
