# Agents and transactions

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 09 · Rebook after a silent timeout

A rail operator changes a departure and a passenger accepts a later train. The booking service sends the exchange request, then loses the connection. The old ticket still appears in the app. Sending another exchange could reserve two seats or invalidate the passenger’s only usable ticket.

```mermaid
flowchart LR
    N0["Exchange request"]
    N1["Booking worker"]
    N2["Outcome check"]
    N3["Ticket wallet"]
    N4["Exchange ledger"]
    N5["Station desk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The booking worker records the exchange before contacting the operator. The outcome check matches the operator’s record to the stored journey and passenger. Confirmed replacements reach the wallet. Ambiguous matches go to the station desk.

### Run the decision

[Original sample](recipe_09.py) · [Expanded function case_09](cases_01_17.py#L94)

Handle repeated taps for one exchange and delayed operator visibility.

```sh
python FDEExamples/lab.py run 9
python FDEExamples/lab.py run 9 --case 2
python FDEExamples/lab.py show 9 --case 2 --save trial09.json
python FDEExamples/lab.py run 9 --input trial09.json
python FDEExamples/test_labs.py -k test_recipe_09
```

### Scenarios and expected results

- Case 1 · Two taps one seat → `{"submissions": 1, "status": "issued", "ticket": "T9"}`
- Case 2 · Conflicting tickets → `{"submissions": 1, "status": "investigate"}`
- Case 3 · One second early → `{"submissions": 1, "status": "pending"}`
- Case 4 · Record visible → `{"submissions": 1, "status": "issued", "ticket": "T9"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "reference": "EX7",
  "taps": [
    0,
    1
  ],
  "poll_second": 31,
  "records": [
    [
      "EX7",
      30,
      "T9"
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which reference survives a lost reply? Can the operator confirm a booking before the train leaves?

**Simpler alternative** · Use a pending status and a reference lookup. AI can summarize tangled correspondence for staff once the booking state is known.

**Measure the cost** · The exchange screen closes faster. Count station desk calls and passenger waiting time until one valid ticket is confirmed.

**Security and operations** · Persist exchange identifiers before submission and reconcile lost replies after restart.

**Before rollout** · During 100 simulated lost responses, require zero duplicate exchanges. Count cases that still need manual resolution two minutes before departure separately.

**Recovery** · Disable automated retries and route unresolved references to station staff. Continue reading operator status so confirmed tickets can still reach passengers.

**Consultant observation** · A timeout tells you what the caller heard. Only the operator can confirm what happened.

---

## 10 · When purchase approval expires

A facilities manager approves a replacement pump at a quoted price. The supplier takes an hour to refresh its stock, and the order sits in a worker queue overnight. By morning the quote has expired and the substitute model costs more. The agent still holds yesterday’s approval.

```mermaid
flowchart LR
    N0["Purchase request"]
    N1["Order builder"]
    N2["Approval check"]
    N3["Purchase order"]
    N4["Approval register"]
    N5["Budget owner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The builder retrieves approved terms and prepares a current order. The purchasing service checks the approval against the proposed order and its own clock as it records the commitment. Changed terms return to the budget owner.

### Run the decision

[Original sample](recipe_10.py) · [Expanded function case_10](cases_01_17.py#L106)

Compare the entire quote and require ISO timestamps with offsets.

```sh
python FDEExamples/lab.py run 10
python FDEExamples/lab.py run 10 --case 2
python FDEExamples/lab.py show 10 --case 2 --save trial10.json
python FDEExamples/lab.py run 10 --input trial10.json
python FDEExamples/test_labs.py -k test_recipe_10
```

### Scenarios and expected results

- Case 1 · Approved purchase → `{"action": "place order"}`
- Case 2 · Substitute costs more → `{"action": "review terms"}`
- Case 3 · Expiry in another zone → `{"action": "renew approval"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "approved": [
    "pump",
    1,
    800
  ],
  "proposed": [
    "pump",
    1,
    800
  ],
  "expiry": "2026-06-03T09:00+00:00",
  "commit": "2026-06-03T08:59+00:00"
}
```

</details>

### Pilot checklist

**Ask** · Which exact model and total did the manager approve? When does that approval expire?

**Simpler alternative** · Use an expiry check and an exact quote comparison. AI may help highlight substitutions buried in lengthy supplier emails.

**Measure the cost** · A buyer submits once. Measure repeat reviews by approvers and supplier delays when authorization expires.

**Security and operations** · Validate model, total and expiry immediately before committing the order.

**Before rollout** · Across all expired, revoked and over-limit test orders, require zero commitments. Track how many valid requests expire while waiting in the queue.

**Recovery** · Pause new commitments, preserve the approval history and send uncommitted drafts to purchasing staff. Reconcile previously issued orders before restarting dispatch.

**Consultant observation** · Treat approval as permission for specific terms at a particular time.

---

## 11 · Issue one credit per service outage

After an internet outage, a customer opens a chat and also calls the contact center. Two representatives ask the assistant to apply the same courtesy credit. Each channel sees an empty account history because the billing view refreshes every ten minutes. Both requests look reasonable in isolation.

```mermaid
flowchart LR
    N0["Credit request"]
    N1["Credit coordinator"]
    N2["Entitlement check"]
    N3["Billing ledger"]
    N4["Incident register"]
    N5["Billing specialist"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The coordinator resolves the customer’s affected service against the incident register. The entitlement check reserves a unique credit in the billing system. A repeat request reads the original outcome. Disputed incident matches go to a specialist.

### Run the decision

[Original sample](recipe_11.py) · [Expanded function case_11](cases_01_17.py#L118)

One courtesy credit per outage across channels, in cents.

```sh
python FDEExamples/lab.py run 11
python FDEExamples/lab.py run 11 --case 2
python FDEExamples/lab.py show 11 --case 2 --save trial11.json
python FDEExamples/lab.py run 11 --input trial11.json
python FDEExamples/test_labs.py -k test_recipe_11
```

### Scenarios and expected results

- Case 1 · Two distinct outages → `{"account": "A", "outages": [7, 8], "cents": 2400, "denied_channels": []}`
- Case 2 · Unverified outage → `{"account": "A", "outages": [], "cents": 0, "denied_channels": ["chat"]}`
- Case 3 · Same entitlement twice → `{"account": "A", "outages": [7], "cents": 1200, "denied_channels": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "account": "A",
  "eligible_outages": [
    7,
    8
  ],
  "requests": [
    [
      7,
      "chat"
    ],
    [
      8,
      "phone"
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · What earns one credit under the policy? Can the phone and chat teams see the same incident identifier?

**Simpler alternative** · Enforce one credit per entitlement in billing. AI may help match loosely described outage reports to candidate incidents for staff review.

**Measure the cost** · Support closes cases sooner. Count billing corrections and customer contacts until the right credit appears on the statement.

**Security and operations** · Enforce a unique billing key across account, incident and benefit.

**Before rollout** · For 1,000 paired submissions, expect exactly one posting per eligible entitlement. Check the total posted amount and the count of eligible credits incorrectly blocked.

**Recovery** · Stop automatic posting and preserve outstanding reservations. Billing staff should reconcile pending records and approve any correcting entries through the existing adjustment process.

**Consultant observation** · Make both channels return the same receipt for the same benefit.

---

## 12 · Resume supplier onboarding after weeks

A supplier starts onboarding in July, submits its insurance certificate in August and changes its legal name in September. Procurement has already reviewed the original documents. The assistant needs to resume the case without repeating every check or relying on approvals tied to a different legal identity.

```mermaid
flowchart LR
    N0["Supplier update"]
    N1["Case coordinator"]
    N2["Readiness check"]
    N3["Vendor registry"]
    N4["Milestone store"]
    N5["Procurement desk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

Each update wakes the case coordinator, which loads the latest milestones and recalculates affected checks. The readiness check releases a complete case to the registry. Missing or conflicting evidence reaches the procurement desk with a specific reason.

### Run the decision

[Original sample](recipe_12.py) · [Expanded function case_12](cases_01_17.py#L130)

Keep training while reopening identity-dependent checks.

```sh
python FDEExamples/lab.py run 12
python FDEExamples/lab.py run 12 --case 2
python FDEExamples/lab.py show 12 --case 2 --save trial12.json
python FDEExamples/lab.py run 12 --input trial12.json
python FDEExamples/test_labs.py -k test_recipe_12
```

### Scenarios and expected results

- Case 1 · Current evidence → `{"ready": true, "repeat": []}`
- Case 2 · Legal identity changed → `{"ready": false, "repeat": ["tax", "insurance"]}`
- Case 3 · Coverage expires today → `{"ready": false, "repeat": ["insurance"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "identity_revision": 3,
  "approvals": {
    "tax": 3,
    "insurance": 3
  },
  "training_complete": true,
  "insurance_days_left": 30
}
```

</details>

### Pilot checklist

**Ask** · Which approvals depend on the supplier name? Who verifies whether a rename changed the legal entity?

**Simpler alternative** · Track document versions and approval dependencies in a checklist. Use AI to flag inconsistent names across lengthy attachments for reviewer confirmation.

**Measure the cost** · Procurement resumes a file quickly. How many documents does the supplier have to submit again?

**Security and operations** · Invalidate dependent checks when their underlying evidence version changes.

**Before rollout** · Require every activated supplier in the pilot to have current evidence for all required checks. Measure unnecessary repeated reviews per revised case.

**Recovery** · Freeze automatic activation, export open cases with milestone histories and assign each to a named reviewer. Keep accepting documents without advancing case status.

**Consultant observation** · Attach each approval to its evidence so the next reviewer knows exactly what changed.

---

## 13 · Choose among similar internal tools

A fulfillment assistant can look up parcels, request redelivery or change a shipping address. Several internal tools mention delivery in their descriptions. A customer asking where a package went should receive a tracking answer. The same words also appear in tools that can permanently change the shipment.

```mermaid
flowchart LR
    N0["Parcel question"]
    N1["Tool selector"]
    N2["Execution gate"]
    N3["Carrier adapter"]
    N4["Tool registry"]
    N5["Dispatch lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The selector reads a curated registry and proposes a typed operation. The gate checks the caller’s current role, parcel ownership and requested effect. The adapter receives only validated parameters. Unresolved requests go to a dispatch lead.

### Run the decision

[Original sample](recipe_13.py) · [Expanded function case_13](cases_01_17.py#L141)

Choose the smallest authorized action after checking the parcel state.

```sh
python FDEExamples/lab.py run 13
python FDEExamples/lab.py run 13 --case 2
python FDEExamples/lab.py show 13 --case 2 --save trial13.json
python FDEExamples/lab.py run 13 --input trial13.json
python FDEExamples/test_labs.py -k test_recipe_13
```

### Scenarios and expected results

- Case 1 · Confirmed change → `{"tool": "move"}`
- Case 2 · Already delivered → `{"tool": "review"}`
- Case 3 · Consent still missing → `{"tool": "ask confirmation"}`
- Case 4 · Tracking only → `{"tool": "track"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "intent": "move",
  "shipment": "open",
  "permissions": [
    "read",
    "move"
  ],
  "confirmed": true
}
```

</details>

### Pilot checklist

**Ask** · Which tools can change the parcel record? What wording does a customer use just to request tracking?

**Simpler alternative** · Give customers separate tracking and change buttons. Consider AI when requests arrive as free text across multiple channels.

**Measure the cost** · The operator chooses a tool faster. Count time spent by administrators reversing actions in the wrong system.

**Security and operations** · Exclude write tools from tracking sessions and enforce permissions at execution.

**Before rollout** · Require zero writes on the read-only evaluation set. For eligible changes, measure successful confirmed updates separately from unnecessary transfers to dispatch.

**Recovery** · Remove write operations from the registry and block them at the gateway. Retain tracking lookups and send pending change requests to dispatch.

**Consultant observation** · Limit available actions before interpreting the request, then verify authority again at execution.

---

## 14 · Book across a clock change

A coordinator in London wants to reserve a remote lab in New York every Tuesday at 10 a.m. London time. The two cities change clocks on different dates. A second team can reserve the same equipment while the assistant is waiting for the organizer to confirm.

```mermaid
flowchart LR
    N0["Meeting request"]
    N1["Series planner"]
    N2["Reservation check"]
    N3["Calendar invite"]
    N4["Zone rules"]
    N5["Lab coordinator"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The planner expands the local recurrence using time zone rules. The reservation service checks each interval against the lab’s authoritative schedule. Confirmed slots produce invitations. Collisions or ambiguous local times return to the coordinator.

### Run the decision

[Original sample](recipe_14.py) · [Expanded function case_14](cases_01_17.py#L150)

Use supplied calendar offsets in minutes for each individual date.

```sh
python FDEExamples/lab.py run 14
python FDEExamples/lab.py run 14 --case 2
python FDEExamples/lab.py show 14 --case 2 --save trial14.json
python FDEExamples/lab.py run 14 --input trial14.json
python FDEExamples/test_labs.py -k test_recipe_14
```

### Scenarios and expected results

- Case 1 · Partial series approved → `{"reserved": ["2026-03-03T05:00"], "conflicts": ["2026-03-10T06:00"]}`
- Case 2 · Entire series required → `{"reserved": [], "conflicts": ["2026-03-10T06:00"]}`
- Case 3 · Previous calendar day → `{"reserved": ["2026-03-02T19:00"], "conflicts": []}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "london_time": "10:00",
  "partial": true,
  "occurrences": [
    [
      "2026-03-03",
      0,
      -300,
      false
    ],
    [
      "2026-03-10",
      0,
      -240,
      true
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Whose local clock anchors the series? What happens if only the third Tuesday is unavailable?

**Simpler alternative** · Use a time-zone-aware scheduler and per-date reservations. AI can help interpret informal scheduling emails before the organizer confirms a preview.

**Measure the cost** · Scheduling saves a call. Track hours lost to missed appointments and rescheduling across time zones.

**Security and operations** · Expand each occurrence using local calendar rules before checking equipment availability.

**Before rollout** · Require every invitation to match a confirmed reservation and the organizer’s intended local time. Test clock transitions, adjacent reservations and two simultaneous organizers.

**Recovery** · Pause series expansion and preserve existing reservations. Give the coordinator a list of future discrepancies and send corrections only after the revised times are accepted.

**Consultant observation** · Show the exceptional dates before asking anyone to accept the entire series.

---

## 15 · Undo a bulk catalog edit

An assistant standardizes size labels across a marketplace. A merchant reports that it converted a product family incorrectly. Meanwhile, editors have fixed some labels and changed descriptions on the same listings. Restoring yesterday’s entire catalog would erase legitimate work that happened after the batch ran.

```mermaid
flowchart LR
    N0["Undo request"]
    N1["Change planner"]
    N2["Version check"]
    N3["Catalog writer"]
    N4["Batch journal"]
    N5["Merchandising"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The planner loads the original values and write versions from the batch journal. The catalog writer applies a conditional field update only when the version check passes. Merchandising receives conflicting labels with their full edit history.

### Run the decision

[Original sample](recipe_15.py) · [Expanded function case_15](cases_01_17.py#L160)

Only undo a field if both its revision and written value still match.

```sh
python FDEExamples/lab.py run 15
python FDEExamples/lab.py run 15 --case 2
python FDEExamples/lab.py show 15 --case 2 --save trial15.json
python FDEExamples/lab.py run 15 --input trial15.json
python FDEExamples/test_labs.py -k test_recipe_15
```

### Scenarios and expected results

- Case 1 · Untouched size → `{"patches": {"A": {"size": "S", "revision": 3}}, "skipped": []}`
- Case 2 · Editor changed label → `{"patches": {}, "skipped": ["B"]}`
- Case 3 · Same value new revision → `{"patches": {}, "skipped": ["C"]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "rows": [
    [
      "A",
      "S",
      "M",
      2,
      "M",
      2
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which labels did the batch change? Who edited those same fields afterward?

**Simpler alternative** · Keep a field history and restore only unchanged batch outputs. AI may suggest mappings for ambiguous legacy labels before reviewers approve them.

**Measure the cost** · Merchandising edits thousands of items at once. Measure restoration work by catalog owners and price disputes handled at checkout.

**Security and operations** · Compare current field versions with recorded batch writes before restoring values.

**Before rollout** · Every changed field must reconcile to a restoration, prior reversal or documented conflict. Require zero overwritten intervening edits in the pilot batch.

**Recovery** · Stop reversal workers if counts disagree. Keep the affected product family on manual review and use the reversal journal to reconstruct each disputed field.

**Consultant observation** · Undo the smallest change you can prove still belongs to the batch.

---

## 16 · Hand a live case to a person

A customer has explained a missing shipment twice and now wants a supervisor. The assistant can open a ticket, but the support queue is full. If it declares the transfer complete too early, nobody owns the conversation. If it keeps replying after pickup, the customer gets conflicting instructions.

```mermaid
flowchart LR
    N0["Help request"]
    N1["Handoff builder"]
    N2["Ownership check"]
    N3["Agent console"]
    N4["Case history"]
    N5["Queue supervisor"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The builder prepares a concise case summary from the conversation and recorded actions. An ownership check coordinates pickup with the agent console. While the case waits, the customer sees its status. Overdue transfers alert the queue supervisor.

### Run the decision

[Original sample](recipe_16.py) · [Expanded function case_16](cases_01_17.py#L171)

Simulate ordered claims and reject replies from older ownership epochs.

```sh
python FDEExamples/lab.py run 16
python FDEExamples/lab.py run 16 --case 2
python FDEExamples/lab.py show 16 --case 2 --save trial16.json
python FDEExamples/lab.py run 16 --input trial16.json
python FDEExamples/test_labs.py -k test_recipe_16
```

### Scenarios and expected results

- Case 1 · Named pickup → `{"owner": "Ana", "generation": 6, "send_bot_reply": false}`
- Case 2 · Stale claim → `{"owner": "queue", "generation": 5, "send_bot_reply": false}`
- Case 3 · Simultaneous claims → `{"owner": "Ana", "generation": 6, "send_bot_reply": false}`
- Case 4 · Bot still owns case → `{"owner": "bot", "generation": 5, "send_bot_reply": true}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "owner": "queue",
  "generation": 5,
  "acceptances": [
    [
      "Ana",
      5
    ]
  ],
  "reply_token": 4
}
```

</details>

### Pilot checklist

**Ask** · Who owns the case while a supervisor is unavailable? What confirms that a person has taken over?

**Simpler alternative** · Use explicit waiting and accepted states. AI can prepare a short handoff summary when long conversations make repetition costly.

**Measure the cost** · The bot finishes early. Time how long the next agent spends reconstructing context and how often customers repeat themselves.

**Security and operations** · Disable automated replies atomically when the supervisor accepts ownership.

**Before rollout** · Track time from transfer request to human acceptance. In every test, require exactly one active owner and zero automated replies after handoff.

**Recovery** · Route new requests directly to the staffed queue. Reconcile waiting cases against accepted ownership records and assign each unanswered case to a supervisor.

**Consultant observation** · Keep a visible owner throughout the wait and stop automated replies when a person takes over.

---
