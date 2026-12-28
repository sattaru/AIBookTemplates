# Operating at scale

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 17 · Keep the rush out of the live queue

A print shop receives 900 custom poster orders just before a festival. The same image workers handle overnight catalog previews. Customers refreshing the checkout page submit duplicate jobs, and a preview that normally takes ten seconds now arrives after the buyer has left.

```mermaid
flowchart LR
    N0["Preview requests"]
    N1["Class queues"]
    N2["Deadline check"]
    N3["Preview workers"]
    N4["Job ledger"]
    N5["Print desk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The intake service looks up the order revision in a job ledger before placing work in a queue. The dispatcher compares estimated finish time with the promised deadline. Late checkout requests go to the print desk for alternatives.

### Run the decision

[Original sample](recipe_17.py) · [Expanded function case_17](cases_01_17.py#L180)

Deduplicate order and artwork pairs. Each render needs ten seconds.

```sh
python FDEExamples/lab.py run 17
python FDEExamples/lab.py run 17 --case 2
python FDEExamples/lab.py show 17 --case 2 --save trial17.json
python FDEExamples/lab.py run 17 --input trial17.json
python FDEExamples/test_labs.py -k test_recipe_17
```

### Scenarios and expected results

- Case 1 · Refresh and new artwork → `{"served": 3, "waiting": 0, "bulk": 2, "duplicates": 1}`
- Case 2 · Overallocated pool → `{"action": "check capacity"}`
- Case 3 · One render cycle → `{"served": 2, "waiting": 1, "bulk": 1, "duplicates": 1}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "orders": [
    [
      "A",
      1
    ],
    [
      "A",
      1
    ],
    [
      "B",
      1
    ],
    [
      "B",
      2
    ]
  ],
  "workers": 3,
  "reserved": 2,
  "seconds": 20,
  "batch_jobs": 10
}
```

</details>

### Pilot checklist

**Ask** · How long will a buyer wait for a preview? How many jobs come from refreshing the same order?

**Simpler alternative** · Separate live and batch queues and cap repeated jobs. Consider AI forecasting only when recurring peaks justify scheduling extra capacity ahead of time.

**Measure the cost** · The live queue looks shorter. Measure the age of deferred jobs and the evening shift’s overtime to clear them.

**Security and operations** · Deduplicate preview requests by order and artwork revision.

**Before rollout** · In a fixed-load replay, count duplicate renders and late promises. Require zero duplicates and at least 99 of every 100 admitted previews delivered on time.

**Recovery** · Pause catalog dispatch, drain active jobs and return new checkout requests to the previous proof service. Keep the job ledger available for repeat submissions.

**Consultant observation** · Measure whether the preview arrives before checkout abandonment, even when total processing volume looks healthy.

---

## 18 · Find the silence in a voice call

Callers asking a parcel carrier for delivery status repeat their tracking number because the line goes quiet. The speech team points to fast transcripts, while the model team reports fast responses. Neither dashboard includes the wait between the last spoken syllable and the first audible reply.

```mermaid
flowchart LR
    N0["Call audio"]
    N1["Turn assembler"]
    N2["Completeness gate"]
    N3["Spoken status"]
    N4["Parcel records"]
    N5["Live operator"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The turn assembler combines speech fragments, retrieves the matching parcel record and timestamps each boundary. The gate checks for a complete, unambiguous match. An operator receives unresolved calls with the fragments already collected.

### Run the decision

[Original sample](recipe_18.py) · [Expanded function case_18](cases_18_34.py#L9)

Do not start the reply until the caller has finished the number.

```sh
python FDEExamples/lab.py run 18
python FDEExamples/lab.py run 18 --case 2
python FDEExamples/lab.py show 18 --case 2 --save trial18.json
python FDEExamples/lab.py run 18 --input trial18.json
python FDEExamples/test_labs.py -k test_recipe_18
```

### Scenarios and expected results

- Case 1 · Fast lookup → `{"action": "reply", "silence_ms": 740}`
- Case 2 · Gateway adds delay → `{"action": "investigate", "silence_ms": 890}`
- Case 3 · Exactly on budget → `{"action": "reply", "silence_ms": 800}`
- Case 4 · Pause between digits → `{"action": "wait", "silence_ms": null}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "complete": true,
  "lookup_ms": 110,
  "playback_buffer_ms": 40,
  "budget_ms": 800
}
```

</details>

### Pilot checklist

**Ask** · Where do callers repeat digits? Can we hear a recording with pauses between groups?

**Simpler alternative** · Start with a spoken acknowledgment after the full number. Try a learned pause detector only if fixed delays repeatedly cut off slower speakers.

**Measure the cost** · A call ends sooner. Check whether customers hang up during silence and how much repeat-call time lands on the next shift.

**Security and operations** · Trace the last inbound syllable through gateway buffering to handset playback.

**Before rollout** · Across 500 replayed calls, target a 95th percentile below 1.5 seconds to meaningful speech, with fewer than five interruptions and zero wrong-parcel responses.

**Recovery** · Restore the previous turn detector, disable speculative lookups and keep the shared timing trace. Route ambiguous tracking numbers to a live operator.

**Consultant observation** · Time both ends of the conversation. Count interrupted callers alongside seconds saved.

---

## 19 · Choose a model by cost per accepted job

A retailer uses a large model to turn supplier descriptions into product cards. Most cards need little more than a size and color. A smaller model looks cheaper until editors start correcting incompatible dimensions on multipacks. The merchandising lead wants a budget estimate that includes those corrections.

```mermaid
flowchart LR
    N0["Supplier rows"]
    N1["Model router"]
    N2["Attribute checks"]
    N3["Approved cards"]
    N4["SKU rules"]
    N5["Catalog editor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The router uses the product category and packaging rules to select a model. A validator compares the generated attributes with supplier evidence. Unresolved differences reach an editor, whose correction time contributes to the routing decision.

### Run the decision

[Original sample](recipe_19.py) · [Expanded function case_19](cases_18_34.py#L30)

Each route supplies [fees including retries, minutes, accepted, first pass].

```sh
python FDEExamples/lab.py run 19
python FDEExamples/lab.py run 19 --case 2
python FDEExamples/lab.py show 19 --case 2 --save trial19.json
python FDEExamples/lab.py run 19 --input trial19.json
python FDEExamples/test_labs.py -k test_recipe_19
```

### Scenarios and expected results

- Case 1 · Simpler catalog → `{"action": "pilot", "reason": "both gates passed"}`
- Case 2 · Multipack repairs → `{"action": "hold", "reason": "cost"}`
- Case 3 · Exactly ten percent savings → `{"action": "pilot", "reason": "both gates passed"}`
- Case 4 · Exactly one point lost → `{"action": "hold", "reason": "quality"}`
- Case 5 · Zero accepted → `{"action": "hold", "reason": "insufficient data"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "cards": 100,
  "original": [
    800,
    4,
    100,
    96
  ],
  "candidate": [
    300,
    10,
    100,
    96
  ],
  "rate_cents": 50
}
```

</details>

### Pilot checklist

**Ask** · Which product families trigger corrections? Does the editing timer include rejected drafts?

**Simpler alternative** · Use a template for standardized supplier feeds. Try a model for inconsistent descriptions if the labor saved survives correction costs.

**Measure the cost** · The model bill falls by $5. Twelve extra editing minutes at $30 an hour cost $6. The batch now costs $1 more.

**Security and operations** · Test routing thresholds against multiple family baselines using exact arithmetic.

**Before rollout** · Allow a family to switch only when cost per accepted card falls at least 10% and first-pass acceptance drops by less than one percentage point.

**Recovery** · Pin the affected product family to the previous model, retain the generated drafts and have editors review queued exceptions before releasing those cards.

**Consultant observation** · Give editors a stopwatch and a reject option before choosing the cheaper route.

---

## 20 · Catch a prompt regression before release

A customer support team changes its prompt to make replies friendlier. The answers sound warmer, but several drafts now promise weekend collection in districts where collection runs only on weekdays. Reviewers discover the issue because one dispatcher happens to read a customer email.

```mermaid
flowchart LR
    N0["Prompt candidate"]
    N1["Paired replay"]
    N2["Release rules"]
    N3["Version registry"]
    N4["Case library"]
    N5["Dispatch reviewer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The replay runner feeds identical cases to the current prompt and the candidate. Release rules compare factual checks and blind tone ratings. A dispatcher resolves disputed statements before a passing version enters the registry.

### Run the decision

[Original sample](recipe_20.py) · [Expanded function case_20](cases_18_34.py#L61)

Check each [district, weekday] commitment against the frozen calendar.

```sh
python FDEExamples/lab.py run 20
python FDEExamples/lab.py run 20 --case 2
python FDEExamples/lab.py show 20 --case 2 --save trial20.json
python FDEExamples/lab.py run 20 --input trial20.json
python FDEExamples/test_labs.py -k test_recipe_20
```

### Scenarios and expected results

- Case 1 · Supported pickup → `{"release": true, "blocked": []}`
- Case 2 · Weekend promise → `{"release": false, "blocked": ["East"]}`
- Case 3 · Half prefer tone → `{"release": true, "blocked": []}`
- Case 4 · Unknown district → `{"release": false, "blocked": ["Hill"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "evaluated": 80,
  "tone_wins": 54,
  "promises": [
    [
      "West",
      "Sat"
    ]
  ],
  "calendar": {
    "West": [
      "Sat"
    ]
  }
}
```

</details>

### Pilot checklist

**Ask** · Who authorizes weekend pickups? Which districts changed calendars since the last release?

**Simpler alternative** · Render approved dates directly from the schedule. Use AI for varied customer wording only if the date survives unchanged.

**Measure the cost** · Prompt authors ship faster. Count extra review minutes and repaired responses in the weakest language group.

**Security and operations** · Compare extracted dates against frozen district calendars across both prompts.

**Before rollout** · Require zero unsupported promises across the critical suite, no new unresolved date ambiguities and a candidate preference in at least half the blinded tone comparisons.

**Recovery** · Restore the previous prompt bundle by version, pause unsent drafts from the failed version and send affected district cases to dispatch for a fresh review.

**Consultant observation** · One impossible promise can cost more than hundreds of warmer greetings.

---

## 21 · Compare a replacement model in shadow

A rental company wants to replace the model that summarizes vehicle return inspections. Staff rely on those summaries to decide which photos to check. Old examples lack recent vehicle types, and running both models in the live workflow could create duplicate inspection tickets.

```mermaid
flowchart LR
    N0["Inspection events"]
    N1["Shadow runner"]
    N2["Difference filter"]
    N3["Trial report"]
    N4["Input snapshots"]
    N5["Fleet reviewer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The production service continues serving its usual results. A separate runner reads the same frozen input and candidate output stays in an evaluation store. The filter sends material differences to a fleet reviewer and aggregates resolved decisions.

### Run the decision

[Original sample](recipe_21.py) · [Expanded function case_21](cases_18_34.py#L81)

Block any shadow run capable of opening real inspection tickets.

```sh
python FDEExamples/lab.py run 21
python FDEExamples/lab.py run 21 --case 2
python FDEExamples/lab.py show 21 --case 2 --save trial21.json
python FDEExamples/lab.py run 21 --input trial21.json
python FDEExamples/test_labs.py -k test_recipe_21
```

### Scenarios and expected results

- Case 1 · Two missed van panels → `{"action": "review", "changed_pct": 4, "hold_classes": ["van"]}`
- Case 2 · Ticket credentials present → `{"action": "block"}`
- Case 3 · No disagreements → `{"action": "review", "changed_pct": 0, "hold_classes": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "inspections": 200,
  "improvements": 6,
  "missed_classes": [
    "van",
    "van"
  ],
  "can_write": false
}
```

</details>

### Pilot checklist

**Ask** · Which recent vehicles are missing from the test set? Can either summarizer create inspection tickets?

**Simpler alternative** · Use a checklist for standard inspections. Trial AI when long freeform notes obscure which photos inspectors need.

**Measure the cost** · A replacement looks cheaper. Add duplicate inference and evaluator time during the comparison, then separate those temporary costs from ongoing spend.

**Security and operations** · Remove ticket creation credentials from the shadow worker.

**Before rollout** · Require no live shadow writes, no new critical misses on locked cases and enough independent labels per class to meet a predeclared error bound before a limited trial.

**Recovery** · Disable the shadow subscription and drain its queue into the evaluation archive. Leave the production model and existing inspection tickets untouched.

**Consultant observation** · Give the challenger current evidence and read-only access. Verify that a disagreement creates no work order.

---

## 22 · Count the people who stopped replying

A travel desk reports a 95% satisfaction score for its itinerary assistant. Only travelers who reach the final screen can rate the experience. Staff at the service counter say people with disrupted connections frequently abandon the assistant and ask someone to rebuild the trip.

```mermaid
flowchart LR
    N0["Trip starts"]
    N1["Journey joiner"]
    N2["Outcome rules"]
    N3["Cohort report"]
    N4["Desk case log"]
    N5["Service supervisor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

A journey joiner matches assistant sessions with service desk cases using a shared trip reference. Outcome rules distinguish completion, staff recovery and unknown exits. A supervisor checks disputed matches before the team compares traveler groups.

### Run the decision

[Original sample](recipe_22.py) · [Expanded function case_22](cases_18_34.py#L99)

Classify unique trip outcomes, rejecting impossible counts.

```sh
python FDEExamples/lab.py run 22
python FDEExamples/lab.py run 22 --case 2
python FDEExamples/lab.py show 22 --case 2 --save trial22.json
python FDEExamples/lab.py run 22 --input trial22.json
python FDEExamples/test_labs.py -k test_recipe_22
```

### Scenarios and expected results

- Case 1 · Counter outcomes recovered → `{"action": "monitor", "unresolved": 60, "self_service_pct": 70}`
- Case 2 · Travelers vanish → `{"action": "investigate", "unresolved": 120, "self_service_pct": 70}`
- Case 3 · Exactly ten percent unresolved → `{"action": "monitor", "unresolved": 100, "self_service_pct": 70}`
- Case 4 · Double counted rescues → `{"action": "reconcile"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "starts": 1000,
  "independent": 700,
  "assisted": 220,
  "incomplete": 20
}
```

</details>

### Pilot checklist

**Ask** · When can travelers leave a rating? How does a counter agent recognize a trip started online?

**Simpler alternative** · Add an exit reason and counter handoff code. Use AI to group comments once manual review cannot keep pace.

**Measure the cost** · Support sees fewer messages. Ask how many silent customers gave up and how long follow-up staff spend recovering those cases.

**Security and operations** · Join counter rescues to trip identifiers without double counting resumed sessions.

**Before rollout** · Reconcile every trip start to exactly one outcome. Investigate any group whose unknown share exceeds 10% before using its satisfaction score to justify wider rollout.

**Recovery** · Withdraw the joined report if trip identifiers collide. Keep the original feedback data and publish separate counts for assistant starts and service desk recoveries.

**Consultant observation** · Count requests from the first step. Silence alone cannot tell you whether someone succeeded.

---

## 23 · Contain a wave of bad recommendations

A parts distributor discovers that its recommendation engine has suggested an incompatible accessory for several printer models. The catalog team corrected the source record this morning, yet the old recommendation still appears in saved quotes. Sales needs to know which quotes to review first.

```mermaid
flowchart LR
    N0["Saved quotes"]
    N1["Impact scanner"]
    N2["Compatibility gate"]
    N3["Cleared quotes"]
    N4["Version history"]
    N5["Sales lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The scanner traces every quote back to its catalog version and suggested accessory. The gate checks each pair against the corrected compatibility table. A sales lead receives conflicts and missing evidence, with sent quotes first in line.

### Run the decision

[Original sample](recipe_23.py) · [Expanded function case_23](cases_18_34.py#L119)

Each quote contains a list of [printer, accessory] pairs.

```sh
python FDEExamples/lab.py run 23
python FDEExamples/lab.py run 23 --case 2
python FDEExamples/lab.py show 23 --case 2 --save trial23.json
python FDEExamples/lab.py run 23 --input trial23.json
python FDEExamples/test_labs.py -k test_recipe_23
```

### Scenarios and expected results

- Case 1 · Compatible quote → `{"contact": [], "freeze": [], "unaffected": 1}`
- Case 2 · One sent and one saved → `{"contact": ["Q2"], "freeze": ["Q3"], "unaffected": 0}`
- Case 3 · Duplicate items require one call → `{"contact": ["Q9"], "freeze": [], "unaffected": 0}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "quotes": {
    "Q1": [
      [
        "P1",
        "A2"
      ]
    ]
  },
  "sent": [],
  "blocked_pairs": [
    [
      "P1",
      "A1"
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which quotes used the old compatibility rule? Which customers have already placed orders?

**Simpler alternative** · Block known incompatible pairs with a lookup table. Use AI to flag ambiguous accessory names for catalog review when aliases multiply.

**Measure the cost** · A campaign reaches more shoppers. Count returns, service contacts and time spent removing bad recommendations from every channel.

**Security and operations** · Index saved quote lines by compatibility record revision.

**Before rollout** · Require complete disposition records for the affected set, zero incompatible suggestions in the replay and verified owner assignment for every sent quote needing correction.

**Recovery** · If another bad pair appears or lineage is incomplete, stop recommendations for the entire family and let staff select parts from the verified catalog.

**Consultant observation** · A corrected source is only the beginning. Follow each copied recommendation until somebody owns its repair.

---

## 24 · Expand one branch at a time

A regional equipment rental firm wants to extend a reservation assistant from two branches to forty. The pilot branches share a fleet and open on Saturdays. Rural branches handle transfers differently, and their managers worry that a successful pilot could still produce impossible pickup promises.

```mermaid
flowchart LR
    N0["Branch requests"]
    N1["Cohort router"]
    N2["Readiness gate"]
    N3["Local rollout"]
    N4["Branch profiles"]
    N5["Regional lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The router groups branches by hours, transfer rules and staffing. A readiness gate checks local test results and observed workloads before enabling another cohort. The regional lead reviews exceptions and chooses whether to pause a branch.

### Run the decision

[Original sample](recipe_24.py) · [Expanded function case_24](cases_18_34.py#L136)

Rows contain [completed, impossible pickups, staff minutes, prior minutes].

```sh
python FDEExamples/lab.py run 24
python FDEExamples/lab.py run 24 --case 2
python FDEExamples/lab.py show 24 --case 2 --save trial24.json
python FDEExamples/lab.py run 24 --input trial24.json
python FDEExamples/test_labs.py -k test_recipe_24
```

### Scenarios and expected results

- Case 1 · Urban demand → `{"branches": {"Central": "ready"}}`
- Case 2 · Rural exceptions → `{"branches": {"Hill": "pause", "Depot": "pause"}}`
- Case 3 · One completion short → `{"branches": {"A": "wait", "B": "ready"}}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "branches": {
    "Central": [
      112,
      0,
      7,
      9
    ]
  }
}
```

</details>

### Pilot checklist

**Ask** · Who can stop reservations at each site? Which branches require overnight transfers?

**Simpler alternative** · Start with branch calendars and transfer rules. Use AI when interpreting customer descriptions materially improves equipment selection.

**Measure the cost** · Headquarters saves rollout time. Compare local training hours and unresolved incidents per branch before expanding.

**Security and operations** · Replay reservations against closed depots and delayed fleet transfers.

**Before rollout** · Require zero impossible pickup promises in the first 100 bookings at each branch and staff correction time no higher than its own baseline before expanding.

**Recovery** · Turn off the affected branch switch, preserve confirmed bookings and route unfinished requests to its reservation desk. Resume only after the local manager signs off.

**Consultant observation** · Choose the next site for the assumption it can break. Give its manager a working pause switch.

---
