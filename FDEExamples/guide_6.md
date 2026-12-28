# Enterprise and public services

By Praveen Sattaru

[Setup, ROI calculator, AI commentary and deployment](README.md) · Run from the repository root. All inputs are synthetic. System maps show proposed integrations. Tests exercise only the decision logic.

## 43 · Summarize a file within its workspace

A policy analyst drafts a briefing from two internal memos. After a transfer to another team, she can still open the conversation. The summary contains a paragraph from a memo that her new team cannot see. What should happen when she clicks reopen?

[Industry context · Dutch Justice Ministry](https://case-studies.ai/case-studies/engineering-and-research/ER-046-generative-ai-assistant-robin-justice-ministry/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Briefing request"]
    N1["Source resolver"]
    N2["Live access check"]
    N3["Private briefing"]
    N4["Source manifest"]
    N5["Workspace owner"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The resolver pairs each paragraph with a source version. A fresh permission check covers the entire manifest before display. When a source disappears, the workspace owner receives a reference number without excerpts.

### Run the decision

[Original sample](recipe_43.py) · [Expanded function case_43](cases_35_50.py#L92)

Check current workspace grants for every source, without disclosing file names.

```sh
python FDEExamples/lab.py run 43
python FDEExamples/lab.py run 43 --case 2
python FDEExamples/lab.py show 43 --case 2 --save trial43.json
python FDEExamples/lab.py run 43 --input trial43.json
python FDEExamples/test_labs.py -k test_recipe_43
```

### Scenarios and expected results

- Case 1 · All memos permitted → `{"display": true, "action": "open"}`
- Case 2 · Transferred analyst → `{"display": false, "action": "withhold"}`
- Case 3 · Missing provenance → `{"display": false, "action": "withhold"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "workspace": "policy",
  "sources": [
    "A",
    "B"
  ],
  "active_grants": {
    "policy": [
      "A",
      "B"
    ]
  }
}
```

</details>

### Pilot checklist

**Ask** · Which memos contributed to this briefing? How quickly should a team transfer affect saved conversations?

**Simpler alternative** · Use permission-checked source links for short files. Offer generated summaries when reading time warrants tracking every input and checking access again on each view.

**Measure the cost** · A reviewer reads a shorter summary. Include time spent verifying citations and repairing access mistakes across workspaces.

**Security and operations** · Recheck every source permission before serving cached summaries.

**Before rollout** · Count restricted excerpts visible after revocation across all tested surfaces. Track the time users spend regenerating legitimate briefings alongside that count.

**Recovery** · Disable saved briefing display, clear cached previews and let analysts reopen permitted originals directly while the owner checks affected exports.

**Consultant observation** · Test revocation after saving a result. A correct permission check at creation cannot protect a later view.

---

## 44 · Separate a complaint from its update

A resident emails about a blocked drain and later leaves a voicemail correcting the street number. A neighbor reports a second blockage nearby. A single neighborhood summary could send the crew to the wrong house and leave one complaint unanswered.

[Industry context · Anne Arundel County](https://case-studies.ai/case-studies/process-automation/PA-256-constituent-case-summaries-anne-arundel/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Resident message"]
    N1["Event extractor"]
    N2["Reference check"]
    N3["Proposed amendment"]
    N4["Case timeline"]
    N5["Intake officer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The extractor adds a dated claim beside earlier statements in the case timeline. The reference check determines whether staff see a proposed amendment or an unlinked message awaiting identification.

### Run the decision

[Original sample](recipe_44.py) · [Expanded function case_44](cases_35_50.py#L99)

Never dispatch a corrected address directly from a proposed amendment.

```sh
python FDEExamples/lab.py run 44
python FDEExamples/lab.py run 44 --case 2
python FDEExamples/lab.py show 44 --case 2 --save trial44.json
python FDEExamples/lab.py run 44 --input trial44.json
python FDEExamples/test_labs.py -k test_recipe_44
```

### Scenarios and expected results

- Case 1 · Street correction → `{"action": "resolve address"}`
- Case 2 · Neighbor report → `{"action": "separate intake"}`
- Case 3 · Repeated voicemail → `{"action": "ignore repeat"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "reporters": {
    "C7": "R2"
  },
  "reference": "C7",
  "verified_sender": "R2",
  "message_id": "M2",
  "processed": [
    "M1"
  ],
  "changed_address": true
}
```

</details>

### Pilot checklist

**Ask** · Which case number did the caller quote? How does staff verify that the caller can amend that report?

**Simpler alternative** · Match verified reporter and case reference using rules. Use language tools to extract candidate details from voicemail when transcription delays dispatch, with staff confirming amendments.

**Measure the cost** · The intake desk logs fewer complaints. Count how often caseworkers split unrelated issues or reconnect updates to their original files.

**Security and operations** · Match verified reporter and case identifiers before proposing amendments.

**Before rollout** · Sample suggested links weekly and count unrelated messages joined per hundred suggestions. Compare time to first staff response for unlinked messages.

**Recovery** · Suspend linking and return pending messages to intake in receipt order. Preserve officer decisions and flag any disputed addresses before dispatch.

**Consultant observation** · Keep the original address and proposed correction visible together until a dispatcher resolves the conflict.

---

## 45 · Compare coding tools on paired tasks

One assistant finishes a small change in twelve minutes, then a reviewer spends forty minutes repairing tests. A second tool takes longer to write the patch but leaves little work behind. The engineering director needs a fair way to compare the two.

[Industry context · Adevinta](https://case-studies.ai/case-studies/engineering-and-research/ER-137-ai-coding-assistant-pilot-adevinta/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Backlog sample"]
    N1["Pair allocator"]
    N2["Acceptance tests"]
    N3["Effort comparison"]
    N4["Task difficulty"]
    N5["Review lead"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The allocator samples similar tickets within each difficulty band. Reviewers run the same acceptance suite against each candidate. The comparison includes repair time, and the lead examines incomplete pairs before recommending a tool.

### Run the decision

[Original sample](recipe_45.py) · [Expanded function case_45](cases_35_50.py#L112)

Each pair contains writing minutes, review minutes and acceptance for A and B.

```sh
python FDEExamples/lab.py run 45
python FDEExamples/lab.py run 45 --case 2
python FDEExamples/lab.py show 45 --case 2 --save trial45.json
python FDEExamples/lab.py run 45 --input trial45.json
python FDEExamples/test_labs.py -k test_recipe_45
```

### Scenarios and expected results

- Case 1 · Reviewer repairs → `{"minutes": [52, 31], "unfinished": [0, 0], "decision": "B"}`
- Case 2 · Abandoned ticket → `{"minutes": [4, 22], "unfinished": [1, 0], "decision": "incomplete"}`
- Case 3 · Equal human effort → `{"minutes": [10, 10], "unfinished": [0, 0], "decision": "tie"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "tasks": [
    [
      [
        12,
        40,
        true
      ],
      [
        25,
        6,
        true
      ]
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · What counts as an accepted patch? Who records repair time after the author hands it off?

**Simpler alternative** · Improve templates and test automation first. Pilot a coding assistant if repetitive changes remain costly and comparable tickets show lower total effort at equal quality.

**Measure the cost** · Developers finish faster. Compare reviewer minutes, reopened defects and time to merge on tasks of similar difficulty.

**Security and operations** · Rotate tool order across matched tasks to reduce practice effects.

**Before rollout** · Report median paired difference in human minutes for accepted patches by task type, plus the fraction accepted within budget for each tool.

**Recovery** · Pause expansion if completion falls for maintenance tickets. Restore the existing tool choice for that group and inspect unfinished attempts with maintainers.

**Consultant observation** · Rotate tool order across comparable tasks. Give unfinished work its own line in the decision table.

---

## 46 · Retire stale code review comments

A developer renames a configuration option and submits a revision while three automated reviewers are still running. Two reviewers point to the old spelling after the fix lands. The next engineer wastes time searching for a line that no longer exists.

[Industry context · Cloudflare](https://case-studies.ai/case-studies/engineering-and-research/ER-148-multi-agent-code-review-cloudflare/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Patch revision"]
    N1["Review collector"]
    N2["Revision check"]
    N3["Advisory digest"]
    N4["Standards catalog"]
    N5["Maintainer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The collector groups observations by rule, path and changed span. A revision check compares the completed review with the live patch. Maintainers examine conflicting suggestions before a digest appears on the change.

### Run the decision

[Original sample](recipe_46.py) · [Expanded function case_46](cases_35_50.py#L129)

Deduplicate current advisories against each other and prior posts at this head.

```sh
python FDEExamples/lab.py run 46
python FDEExamples/lab.py run 46 --case 2
python FDEExamples/lab.py show 46 --case 2 --save trial46.json
python FDEExamples/lab.py run 46 --input trial46.json
python FDEExamples/test_labs.py -k test_recipe_46
```

### Scenarios and expected results

- Case 1 · Duplicate reviewers → `{"publish": [["a.py", 8, "name"]], "stale": 0}`
- Case 2 · Old revision → `{"publish": [], "stale": 1}`
- Case 3 · Already posted → `{"publish": [], "stale": 0}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "head": 2,
  "findings": [
    [
      2,
      "a.py",
      8,
      "name"
    ],
    [
      2,
      "a.py",
      8,
      "name"
    ]
  ],
  "already_posted": []
}
```

</details>

### Pilot checklist

**Ask** · Which revision did each reviewer read? Can the branch change between the final check and posting a comment?

**Simpler alternative** · Use a linter for deterministic rules and reject obsolete results by revision. Add model review for contextual issues when maintainers confirm enough useful findings.

**Measure the cost** · Review automation posts instantly. Count minutes engineers spend investigating comments on code that has already changed.

**Security and operations** · Check the branch revision immediately before publishing each finding.

**Before rollout** · Count stale and duplicate comments per hundred published advisories. Sample dismissed findings with maintainers to distinguish false alarms from disagreements over style.

**Recovery** · Stop posting digests, mark existing automation comments as historical and restore the ordinary reviewer assignment process while the team checks revision handling.

**Consultant observation** · Check the revision at publication. Deduplicate findings within that revision so a later recurrence can still surface.

---

## 47 · Flag a clause against the right playbook

A procurement analyst uploads a vendor agreement with a confidentiality annex. The first page of the annex looks exactly like a standalone confidentiality agreement. If the assistant switches playbooks halfway through, the reviewer gets contradictory suggestions for the same phrase.

[Industry context · Docusign](https://case-studies.ai/case-studies/document-intelligence/DI-172-contract-review-docusign/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Agreement packet"]
    N1["Clause locator"]
    N2["Playbook check"]
    N3["Review worksheet"]
    N4["Version registry"]
    N5["Contract reviewer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The locator returns page references and original wording. The version registry supplies the approved comparison text for the selected agreement family. Unmapped attachments become open questions on the reviewer's worksheet.

### Run the decision

[Original sample](recipe_47.py) · [Expanded function case_47](cases_35_50.py#L138)

Require the confirmed parent agreement to govern every annex.

```sh
python FDEExamples/lab.py run 47
python FDEExamples/lab.py run 47 --case 2
python FDEExamples/lab.py show 47 --case 2 --save trial47.json
python FDEExamples/lab.py run 47 --input trial47.json
python FDEExamples/test_labs.py -k test_recipe_47
```

### Scenarios and expected results

- Case 1 · Complete packet → `{"action": "draft suggestions", "missing": []}`
- Case 2 · Annex override → `{"action": "confirm playbook", "missing": []}`
- Case 3 · Last page absent → `{"action": "check packet", "missing": [2]}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "family": "vendor",
  "playbooks": {
    "vendor": "M3"
  },
  "selected": "M3",
  "expected_pages": [
    1,
    2
  ],
  "readable_pages": [
    2,
    1
  ],
  "conflicts": []
}
```

</details>

### Pilot checklist

**Ask** · Who selects the agreement family? Which playbook version governs an annex added after the original review?

**Simpler alternative** · Start with reviewer-selected checklists and versioned templates. Try clause retrieval when long agreements bury relevant wording and reviewers can inspect each cited passage.

**Measure the cost** · Contract review speeds up. Track legal escalations and negotiation delays caused by applying the wrong playbook.

**Security and operations** · Bind suggestions to the confirmed agreement family and playbook version.

**Before rollout** · Measure how many discrepancies a reviewer can verify from the linked page. Track missing annexes separately, including attachments that yielded no text.

**Recovery** · Disable suggested edits, retain the discrepancy worksheet and return the complete packet to the reviewer with the last confirmed playbook identifier.

**Consultant observation** · Record the reviewer, agreement family and rule version together. Reopen the review when any governing document changes.

---

## 48 · Distinguish a motion from a vote

A council member proposes moving a hearing to Tuesday. During debate, another member suggests Thursday. The recording cuts out before the chair announces the result. A fluent summary could turn either suggestion into a decision and mislead residents planning to attend.

[Industry context · Rotterdam](https://case-studies.ai/case-studies/document-intelligence/DI-148-council-meeting-minutes-rotterdam/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Meeting audio"]
    N1["Agenda aligner"]
    N2["Outcome check"]
    N3["Draft minutes"]
    N4["Motion register"]
    N5["Council clerk"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The aligner groups timestamped speech by agenda item and motion identifier. The outcome check consults the motion register. Draft minutes retain links to the recording for clerks to resolve disputed passages.

### Run the decision

[Original sample](recipe_48.py) · [Expanded function case_48](cases_35_50.py#L152)

Only a single consistent clerk-confirmed outcome resolves this amendment.

```sh
python FDEExamples/lab.py run 48
python FDEExamples/lab.py run 48 --case 2
python FDEExamples/lab.py show 48 --case 2 --save trial48.json
python FDEExamples/lab.py run 48 --input trial48.json
python FDEExamples/test_labs.py -k test_recipe_48
```

### Scenarios and expected results

- Case 1 · Recorded vote → `{"status": "passed"}`
- Case 2 · Wrong revision → `{"status": "open"}`
- Case 3 · Conflicting records → `{"status": "clerk review"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "motion": "M1",
  "revision": 2,
  "votes": [
    [
      "M1",
      2,
      "passed",
      true
    ]
  ]
}
```

</details>

### Pilot checklist

**Ask** · Who confirms the vote result? How is the latest amendment linked to the motion on the agenda?

**Simpler alternative** · Use a clerk-maintained motion register. Try transcript search when long debates slow evidence lookup, with the clerk confirming outcomes against the official record.

**Measure the cost** · Minutes arrive sooner. Count corrections by the clerk and actions mistakenly started before a vote passed.

**Security and operations** · Link votes to exact motion versions and flag missing audio.

**Before rollout** · Count outcomes incorrectly assigned per meeting and track clerk replay minutes per unresolved motion. Check meetings with amendments as a separate group.

**Recovery** · Disable outcome generation and retain the timestamped transcript. Ask the clerk to reconstruct each outstanding decision from the meeting register and recording.

**Consultant observation** · Require an outcome tied to the precise wording voted on. Missing audio is a reason to seek confirmation.

---

## 49 · Help applicants retake a blurry page

An applicant photographs three pages on an older phone. The middle page catches glare from a window. A generic upload error makes the applicant start over, and the last bus home leaves before the second attempt finishes.

[Industry context · Pennsylvania DHS](https://case-studies.ai/case-studies/document-intelligence/DI-074-benefits-document-legibility-screening-pennsylvania/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Page upload"]
    N1["Quality estimator"]
    N2["Page check"]
    N3["Retake prompt"]
    N4["Session manifest"]
    N5["Intake worker"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The estimator examines one page at a time. The session manifest keeps page order and revision history. An uncertain result routes the accepted submission to a worker for visual inspection.

### Run the decision

[Original sample](recipe_49.py) · [Expanded function case_49](cases_35_50.py#L163)

Preserve the entire prior submission if a retake fails.

```sh
python FDEExamples/lab.py run 49
python FDEExamples/lab.py run 49 --case 2
python FDEExamples/lab.py show 49 --case 2 --save trial49.json
python FDEExamples/lab.py run 49 --input trial49.json
python FDEExamples/test_labs.py -k test_recipe_49
```

### Scenarios and expected results

- Case 1 · Replace middle page → `{"pages": ["A", "D", "C"], "action": "saved"}`
- Case 2 · Window reflection → `{"pages": ["A", "B"], "action": "turn away from window"}`
- Case 3 · No retakes left → `{"pages": ["A"], "action": "offer staff review"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "pages": [
    "A",
    "B",
    "C"
  ],
  "number": 2,
  "upload": "D",
  "defect": "",
  "retries_left": 1
}
```

</details>

### Pilot checklist

**Ask** · Which page triggered the retry? Can the applicant submit for staff review without taking another photograph?

**Simpler alternative** · Start with page previews and a retake button. Add image assessment when recurring defects cause delays and advice improves completion across older devices.

**Measure the cost** · The intake queue shrinks. Count applicant rescans, additional visits and support calls per accepted document.

**Security and operations** · Persist accepted pages independently across failed upload retries.

**Before rollout** · Track readable submissions and abandonment per hundred upload sessions by device category. Include sessions that never reach the final submission screen.

**Recovery** · Switch off retake prompts, preserve acknowledged uploads and send remaining pages through ordinary intake. Reconcile receipt numbers before requesting any resubmission.

**Consultant observation** · Measure completed submissions after a warning. A good warning names the affected page, offers one action and leaves another route open.

---

## 50 · Check the file behind the black bars

A records officer opens a permit preview. A black rectangle covers a resident's name, but copying the paragraph into a text editor reveals it. The publication process checked only the visible page and missed the searchable text underneath.

[Industry context · Berkelland](https://case-studies.ai/case-studies/document-intelligence/DI-132-woo-document-anonymization-berkelland/) · This exercise is an independent design.

```mermaid
flowchart LR
    N0["Permit draft"]
    N1["Detail detector"]
    N2["Export inspection"]
    N3["Release candidate"]
    N4["Redaction notes"]
    N5["Records officer"]
    N0 --> N1 --> N2 --> N3
    N4 --> N1
    N2 -. exception .-> N5
```

The detector marks potential personal details for review. Redaction notes identify approved removals. Export inspection compares the rendered pages and extracted content with those notes before handing the file to the records officer.

### Run the decision

[Original sample](recipe_50.py) · [Expanded function case_50](cases_35_50.py#L179)

Toy literal check on extracted layers. Never authorize publication automatically.

```sh
python FDEExamples/lab.py run 50
python FDEExamples/lab.py run 50 --case 2
python FDEExamples/lab.py show 50 --case 2 --save trial50.json
python FDEExamples/lab.py run 50 --input trial50.json
python FDEExamples/test_labs.py -k test_recipe_50
```

### Scenarios and expected results

- Case 1 · Clean extracted layers → `{"action": "independent review", "hits": []}`
- Case 2 · Name survives in metadata → `{"action": "block", "hits": ["meta"]}`
- Case 3 · Re-export after check → `{"action": "inspect new export"}`

<details><summary>Inspect the first dataset</summary>

```json
{
  "export_id": "F2",
  "inspected_id": "F2",
  "layers": {
    "view": "***",
    "body": "",
    "meta": "",
    "attachments": ""
  },
  "terms": [
    "Zorin"
  ]
}
```

</details>

### Pilot checklist

**Ask** · Which exact file will the public receive? What changes after the records officer approves the preview?

**Simpler alternative** · Use dedicated redaction software and independent export checks. Add automated entity suggestions when reviewers face long files, keeping release approval with the records officer.

**Measure the cost** · An export finishes faster. Measure independent checks of hidden text and remediation time for any disclosure. A time saving cannot justify a privacy failure.

**Security and operations** · Invalidate approval whenever the exported file checksum changes.

**Before rollout** · Measure missed test identifiers per exported layer and track unnecessary removals that make public records harder to understand. Report both at review.

**Recovery** · Hold the publication queue, withdraw affected copies where possible and route them to the records officer for incident handling and independent reinspection.

**Consultant observation** · Tie approval to the reviewed file’s checksum. A changed export needs another inspection, even when the pages look identical.

---
