# AIBookTemplates

By Praveen Sattaru

AI-powered book templates and resources for authors.

## 25 prompts

[Read the PDF](prompts-combined.pdf) or [copy the Markdown prompts](prompts-combined.md).

## The FDE Cookbook by Praveen Sattaru

[Download the AI governance checklist](FDE-Governance-Checklist.pdf) to record customer approvals, test results and open issues before a trial or rollout. The two-page worksheet is designed for printing.

**[Open the engineering labs](FDEExamples/README.md)** for 163 scenarios across 50 recipes, system maps, editable data, a cost calculator, optional local AI commentary and automated tests. Try `python FDEExamples/lab.py run 25 --case 2` from the repository root.

The original 50 short Python labs use sample data to test decisions from the book. Each runs offline with Python 3 and its standard library. No accounts, API keys or package installation are needed.

### Start with one store visit

A shopper visits store 18, but the app remembers store 12. [Read recipe 25](FDEExamples/recipe_25.py) and predict what happens when the aisle record disappears.

Download and extract the repository or clone it. Open a terminal in the folder containing this README and run

```sh
python FDEExamples/recipe_25.py
```

Expect `Recipe 25 passed`. In a scratch copy, move the line beginning with `del aisles` above the assertion that expects aisle 7. Run the scratch copy again. An `AssertionError` shows that the test caught the missing record.

### Run all 50 labs

```sh
python FDEExamples/run_all.py
```

Use `python3` or `py -3` if needed. Keep assertions enabled. Avoid `-O`, `-OO` and the `PYTHONOPTIMIZE` environment variable. The [runner](FDEExamples/run_all.py) stops at the first failure. A successful run ends with `All 50 recipes passed.` These small tests cover the stated inputs only. Test real integrations and recovery before deployment.

## Recipe index


### Discovery and data

- [01  Scope a warehouse pilot](FDEExamples/recipe_01.py)
- [02  Reconcile stock across pack sizes](FDEExamples/recipe_02.py)
- [03  Take manuals into a dead zone](FDEExamples/recipe_03.py)
- [04  Respect access in enterprise search](FDEExamples/recipe_04.py)
- [05  Retire a policy everywhere](FDEExamples/recipe_05.py)
- [06  Route multilingual support tickets](FDEExamples/recipe_06.py)
- [07  Read a freight manifest twice](FDEExamples/recipe_07.py)
- [08  Answer sales questions consistently](FDEExamples/recipe_08.py)

### Agents that take action

- [09  Rebook after a silent timeout](FDEExamples/recipe_09.py)
- [10  When purchase approval expires](FDEExamples/recipe_10.py)
- [11  Issue one credit per service outage](FDEExamples/recipe_11.py)
- [12  Resume supplier onboarding after weeks](FDEExamples/recipe_12.py)
- [13  Choose among similar internal tools](FDEExamples/recipe_13.py)
- [14  Book across a clock change](FDEExamples/recipe_14.py)
- [15  Undo a bulk catalog edit](FDEExamples/recipe_15.py)
- [16  Hand a live case to a person](FDEExamples/recipe_16.py)

### Operating at scale

- [17  Keep the rush out of the live queue](FDEExamples/recipe_17.py)
- [18  Find the silence in a voice call](FDEExamples/recipe_18.py)
- [19  Choose a model by cost per accepted job](FDEExamples/recipe_19.py)
- [20  Catch a prompt regression before release](FDEExamples/recipe_20.py)
- [21  Compare a replacement model in shadow](FDEExamples/recipe_21.py)
- [22  Count the people who stopped replying](FDEExamples/recipe_22.py)
- [23  Contain a wave of bad recommendations](FDEExamples/recipe_23.py)
- [24  Expand one branch at a time](FDEExamples/recipe_24.py)

### Retail and customer service

- [25  Find the right aisle in the right store](FDEExamples/recipe_25.py)
- [26  Stop a caller from bouncing between desks](FDEExamples/recipe_26.py)
- [27  Price a week of suggested meals](FDEExamples/recipe_27.py)
- [28  Keep a gift shortlist in budget](FDEExamples/recipe_28.py)
- [29  Check what a product photo can prove](FDEExamples/recipe_29.py)
- [30  Protect the label in a generated ad](FDEExamples/recipe_30.py)
- [31  Reconcile an ad proposal to its brief](FDEExamples/recipe_31.py)
- [32  Test whether a reminder sells tickets](FDEExamples/recipe_32.py)
- [33  Resolve conflicting venue policies](FDEExamples/recipe_33.py)
- [34  Correct a live match story](FDEExamples/recipe_34.py)

### Industry and logistics

- [35  Catch glare before grading a rotor](FDEExamples/recipe_35.py)
- [36  Test a synthetic defect library](FDEExamples/recipe_36.py)
- [37  Find gaps in inspection rounds](FDEExamples/recipe_37.py)
- [38  Count waste events across frames](FDEExamples/recipe_38.py)
- [39  Protect a two-person delivery slot](FDEExamples/recipe_39.py)
- [40  Isolate holiday demand spikes](FDEExamples/recipe_40.py)
- [41  Prioritize a stock recount](FDEExamples/recipe_41.py)
- [42  Recover a bakery sellout signal](FDEExamples/recipe_42.py)

### Enterprise and public services

- [43  Summarize a file within its workspace](FDEExamples/recipe_43.py)
- [44  Separate a complaint from its update](FDEExamples/recipe_44.py)
- [45  Compare coding tools on paired tasks](FDEExamples/recipe_45.py)
- [46  Retire stale code review comments](FDEExamples/recipe_46.py)
- [47  Flag a clause against the right playbook](FDEExamples/recipe_47.py)
- [48  Distinguish a motion from a vote](FDEExamples/recipe_48.py)
- [49  Help applicants retake a blurry page](FDEExamples/recipe_49.py)
- [50  Check the file behind the black bars](FDEExamples/recipe_50.py)
