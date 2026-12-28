# FDEExamples | Engineering labs

By Praveen Sattaru

Start with a failure you recognize. Run the example, change one input, and predict who will have to act next. Each lab combines a small executable decision with a proposed system map. External services in the diagrams are simulated. The Python code never books tickets, writes to customer systems or decides real applications.

## Try the wrong-store problem

Download the [repository ZIP](https://github.com/sattaru/AIBookTemplates/archive/refs/heads/main.zip) and extract it. Run all commands from the repository root with Python 3.11 or newer. Only the standard library is required.

```sh
python FDEExamples/lab.py list
python FDEExamples/lab.py run 25
python FDEExamples/lab.py run 25 --case 2
python FDEExamples/lab.py run 25 --case 3
python FDEExamples/lab.py run 25 --case 4
```

The first response gives aisle 7 at store 18. The second rejects a late reply from another branch. The third sends the shopper to staff. The fourth asks which branch to use. A confident answer in the wrong store would cost the shopper a wasted trip.

## Make a new dataset

Each case includes fictional inputs and an expected result. Inspect the nested JSON before editing it. Keep the same keys, types and units. Use a new filename for each export.

```sh
python FDEExamples/lab.py show 25 --save store.json
python FDEExamples/lab.py run 25 --input store.json
```

In store.json change only response_store from "18" to "12". Rerun the second command. Expect "discard response". Custom runs display a result without claiming it matches a known answer. Keep personal, customer and confidential data out of these exercises. These examples assume trusted local inputs and omit full schema validation.

## Field manuals

- [01–08 · Discovery and data](guide_1.md)
- [09–16 · Agents and transactions](guide_2.md)
- [17–24 · Operating at scale](guide_3.md)
- [25–34 · Retail and customer service](guide_4.md)
- [35–42 · Industry and logistics](guide_5.md)
- [43–50 · Enterprise and public services](guide_6.md)

## Who is paying the tab?

Run `python FDEExamples/lab.py roi`. Copy [costs.json](costs.json) to a new file and pass that filename after roi for your own comparison. Use a matched batch at the same quality. Measure staff minutes and rates per hour in one currency. Include model fees and incremental infrastructure per batch. Count rework once.

| Measure | Worked batch of 10 accepted jobs |
|---|---|
| Time recovered | 45 minutes at $40/hour = $30 |
| Review | 20 extra minutes at $60/hour = $20 |
| Repairs | 15 extra minutes at $40/hour = $10 |
| Fees | $2 |
| Result | 10 staff minutes freed, $2 net loss, $0.20 lost per accepted job |

ROI here is net capacity value divided by added cost, expressed as a percentage. The example gives −6.25%. Zero added cost yields null. Freed time is not automatically cash saved. Also record delays, rejected jobs, safety and who absorbed the work. Stop if quality deteriorates.

## Optional AI commentary

Every built-in case can request a short explanation after the deterministic check. Use a locally installed, offline model with the [Ollama generation API](https://docs.ollama.com/api/generate). Start your local server, run `ollama list`, and replace MODEL below with an installed local model name. The command does not install models.

```sh
python FDEExamples/lab.py run 25 --case 2 --explain MODEL
```

Only a built-in result and recipe title go to 127.0.0.1 on port 11434 with a fixed instruction. Custom input and commentary cannot be combined. Verify your server is configured for local inference. Treat model output as untrusted text. It cannot change the result. If the server is unavailable, omit the flag. The automated test substitutes a simulated response.

## Testing and deployment

1. Run `python FDEExamples/test_labs.py` for the scenario tests, cost checks and simulated Ollama responses. Run `python FDEExamples/run_all.py` for the original 50 scripts with assertions enabled. Use `python FDEExamples/test_labs.py -k test_recipe_25` to isolate a recipe.
2. For an isolated training deployment, copy the complete FDEExamples folder into a clean workspace with Python. Keep the folder name. Run both suites again from its parent. No web listener, database, secret or network access is needed for the offline tests.
3. Alternatively, build the optional training image from the repository root. Inspect and pin an approved base image before use in a managed environment.

```sh
docker build -f FDEExamples/Dockerfile -t fde-labs:local FDEExamples
docker run --rm --network none --read-only fde-labs:local run 25 --case 2
```

4. For a real pilot, write separate adapters for authoritative records. Authenticate callers, enforce access to each record, validate schema and units, and avoid sensitive logs. Compare read-only results with the current process on approved data. Test concurrent actions, stale data, loss of service and recovery before connecting any write path.
5. Assign an owner. Measure the proposed gate against a real baseline and rehearse the rollback. Require approval for material actions. The fictional thresholds and passing lab tests alone do not establish production readiness.

