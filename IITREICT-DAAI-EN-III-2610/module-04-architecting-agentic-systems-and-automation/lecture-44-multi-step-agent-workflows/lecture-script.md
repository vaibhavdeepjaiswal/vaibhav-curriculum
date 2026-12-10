# <font color='#1d4ed8'>Lecture Script: Multi-Step Agent Workflows</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn "handle service complaints" into five steps, and code the rule | Design a multi-step agent workflow | 24 |
| 2 | Write each step as a node and chain them with LangGraph | Break a goal into steps the agent can execute | 30 |
| 3 | Run eight complaints, find the failing step from the logs | Chain tools and reasoning across steps | 32 |
| 4 | Fix one step, re-test, and read what is still wrong | Test and debug a multi-step agent | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> In Lecture 41 the small model could not plan two tool steps on its own. Today we plan the steps in code and let the model do only the parts that need language. LangGraph comes with LangChain (`pip install langchain`). The model is local Qwen2.5-1.5B-Instruct; every output below is real. A full run of eight complaints takes a few minutes on a CPU.

---

## <font color='blue'>Scenario</font>

ZipEV is an Ola Electric-style scooter brand. Owners message the service desk about batteries, brakes, charging and the app. For each message the desk must find the scooter, check the warranty, and reply with the right decision: free or paid repair.

| scooter_id | model | purchase_date | km | battery_warranty_until |
|:--|:--|:-:|:-:|:-:|
| ZS1001 | S1 Pro | 2023-08-09 | 16217 | 2026-08-08 |

`zipev_messages.csv` holds eight owner messages, with the correct scooter and issue for testing.

> <font color="red">**🎯 Instructor Note**</font> Ola Electric is only the setting. Don't say it uses this process or data. The 120 scooters, the warranty rule and the 8 messages are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

One prompt that says "read the message, look up the scooter, apply the warranty and reply" asks a small model to plan, look up, calculate and write at once. When it goes wrong, you can't tell which part failed.

> <font color='purple'>**How do we split the job into steps, chain them, and find the step that breaks?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "In a 5-step workflow, which step do you expect to fail most: reading the message, looking up the scooter, applying the rule, writing the reply, or checking it?" Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You have built single agents and called tools. Today the steps are fixed and chained.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | a Python function for the rule | decide which steps need an LLM and which need code |
| 2 | `StateGraph`, nodes, edges, a shared state | each step reads the state and adds to it |
| 3 | a log in the state, a test table | find the step that fails |
| 4 | a fixed template, a stricter check | fix one step, re-test all |

---

## <font color='blue'>How: From One Big Prompt to a Tested Chain</font>

```mermaid
flowchart LR
    A["Topic 1<br>Design the steps"] --> B["Topic 2<br>Build the chain"]
    B --> C["Topic 3<br>Find the weak step"]
    C --> D["Topic 4<br>Fix and re-test"]
    D --> E["Closing<br>Ready for the desk?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn "Handle Service Complaints" into Five Steps, and Code the Rule</font> `24 min`

> <font color='purple'>**Which parts of this job need language, and which need exact rules?**</font>

### <font color='green'>Example: the inbox</font>

```python
import json, re
import pandas as pd
fleet = pd.read_csv("zipev_scooters.csv")
inbox = pd.read_csv("zipev_messages.csv")
print(fleet.shape, inbox.shape)
print(inbox[["message_id", "text"]].to_string(index=False))
```

**Output**

```
(120, 5) (8, 4)
message_id                                                                              text
        M1 My scooter ZS1042 battery drains from 100% to 40% in one short ride. Please help.
        M2                                  Brakes on ZS1007 make a loud squeak when I stop.
        M3                                   The app won't connect to my scooter, id ZS1088.
        M4                                        zs1015 battery not holding charge any more
        M5                       Charger light stays red and scooter ZS1063 does not charge.
        M6                          Scooter ZS 1101 battery dies overnight even when parked.
        M7                            ZS1042 front brake feels loose after the last service.
        M8                           My ZS1088 shows battery 80% then switches off suddenly.
```

#### <font color='#c2410c'>Code Explanation</font>

- Owners write IDs in different ways: "zs1015", "ZS 1101". Reading free text needs language skills.

| Step | Job | Needs | Done by |
|:--|:--|:--|:--|
| 1 extract | find the scooter ID and issue in the message | reading free text | LLM |
| 2 lookup | fetch the scooter's record | exact match | code |
| 3 decide | apply the warranty rule | exact rule | code |
| 4 draft | write the reply | friendly language | LLM |
| 5 verify | check the reply states the decision | exact check | code |

### <font color='green'>Extending it: the warranty rule as code</font>

**Predict before running: What will happen?**

```python
TODAY = "2026-12-11"
def warranty(rec, issue):
    if issue == "battery":
        ok = TODAY <= rec["battery_warranty_until"] and rec["km"] < 50000
        return "free battery repair" if ok else "paid battery repair"
    one_year = str(int(rec["purchase_date"][:4]) + 1) + rec["purchase_date"][4:]
    return "free repair" if TODAY <= one_year else "paid repair"
rec = fleet.set_index("scooter_id").loc["ZS1042"]
print(warranty(rec, "battery"), "|", warranty(rec, "brakes"))
```

**Output**

```
free battery repair | paid repair
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 to 5** Battery: free while the battery warranty date hasn't passed and the scooter has done under 50,000 km.
- **Lines 6 and 7** Everything else: free only in the first year after purchase.
- ZS1042 was bought in March 2025: its battery is covered, its brakes no longer are. A rule like this must never be left to a model to "reason out".

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
steps = {"extract": "llm", "lookup": "code", "decide": "code", "draft": "llm", "verify": "code"}
print(list(steps.values()).count("code"), [s for s, who in steps.items() if who == "llm"])
```

**Options:**
- A) 2 ['lookup', 'decide']
- B) 3 ['extract', 'draft']
- C) 3 ['draft', 'extract']
- D) 5 ['extract', 'draft']

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: three steps are code, and the list holds the LLM steps.
- **B)** Correct: lookup, decide and verify are code; extract and draft use the LLM.
- **C)** Wrong: the list keeps the dict's order.
- **D)** Wrong: `count("code")` counts only code steps.

---

## <font color='blue'>Topic 2: Write Each Step as a Node and Chain Them with LangGraph</font> `30 min`

> <font color='purple'>**How does each step hand its result to the next?**</font>

### <font color='green'>Example: the model</font>

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
def llm(prompt, n=120):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=n, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
print("ready")
```

**Output**

```
ready
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `n` caps the reply length, so each step can ask for as much as it needs.

### <font color='green'>Extending it: steps 1 and 2 as nodes</font>

```python
def extract(state):
    raw = llm('Return only JSON like {"scooter_id": "ZS1042", "issue": "battery"}. issue must be one of battery, brakes, charging, app.\nMessage: ' + state["text"], 40)
    m = re.search(r"\{.*?\}", raw, re.S)
    got = json.loads(m.group(0)) if m else {}
    return {"scooter_id": got.get("scooter_id", ""), "issue": got.get("issue", ""), "log": state["log"] + [f"extract -> {got}"]}
def lookup(state):
    if state["scooter_id"] not in fleet["scooter_id"].values:
        return {"record": None, "log": state["log"] + ["lookup -> not found"]}
    return {"record": fleet.set_index("scooter_id").loc[state["scooter_id"]].to_dict(), "log": state["log"] + ["lookup -> ok"]}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A **node** is a function that takes the shared **state** (a dict) and returns only the keys it changes.
- **Lines 3 and 4** Pull the first `{...}` out of the reply, in case the model adds words around the JSON.
- **Line 5** Every node adds a line to `log`. This is what will let us find failures later.
- **Lines 7 and 8** An unknown ID doesn't crash the chain; it records "not found".

### <font color='green'>Extending it: steps 3, 4 and 5</font>

```python
def decide(state):
    d = "send to human" if state["record"] is None else warranty(state["record"], state["issue"])
    return {"decision": d, "log": state["log"] + [f"decide -> {d}"]}
def draft(state):
    reply = llm(f"Write a two-sentence reply to this customer. Decision: {state['decision']}. Issue: {state['issue']}. Do not promise anything else.\nCustomer: {state['text']}", 80)
    return {"reply": reply, "log": state["log"] + ["draft -> done"]}
def verify(state):
    ok = state["decision"].split()[0] in state["reply"].lower()
    return {"verified": ok, "log": state["log"] + [f"verify -> {ok}"]}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The decision comes from code, using the record that step 2 found.
- **Line 5** The draft step gets the decision as an input. The model only writes words around it.
- **Line 8** The check: does the reply contain "free" or "paid", the first word of the decision?

### <font color='green'>Extending it: chain the nodes</font>

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
class Ticket(TypedDict, total=False):
    text: str; scooter_id: str; issue: str; record: dict; decision: str; opener: str; reply: str; verified: bool; log: list
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** The state's shape: every key any step reads or writes. `total=False` means keys can be added step by step.

```python
def build(nodes):
    g = StateGraph(Ticket)
    for name, fn in nodes:
        g.add_node(name, fn)
    names = [n for n, _ in nodes]
    for a, b in zip([START] + names, names + [END]):
        g.add_edge(a, b)
    return g.compile()
workflow = build([("extract", extract), ("lookup", lookup), ("decide", decide), ("draft", draft), ("verify", verify)])
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** Register each step as a node.
- **Lines 6 and 7** Connect START → extract → lookup → decide → draft → verify → END.
- **Line 8** `compile()` turns the plan into something you can run with `.invoke()`.
- `build` takes the list of steps, so we can swap one step later without rewriting the chain.

### <font color='green'>Extending it: run one complaint</font>

**Predict before running: What will happen?**

```python
out = workflow.invoke({"text": inbox.loc[0, "text"], "log": []})
print(*out["log"], sep="\n")
print("REPLY:", out["reply"])
```

**Output**

```
extract -> {'scooter_id': 'ZS1042', 'issue': 'battery'}
lookup -> ok
decide -> free battery repair
draft -> done
verify -> True
REPLY: I'm sorry to hear that your scooter's battery is draining so quickly. We will arrange for a free battery repair as promised. Thank you for bringing it to our attention.
```

#### <font color='#c2410c'>Code Explanation</font>

- The log shows every step and its result. All five worked for M1.
- "As promised" is a small invented phrase: nobody promised anything. Keep it in mind.

### <font color='purple'>Quiz 2</font>

**Question:** Nodes add to the log by building a new list. What does this print?

```python
state = {"log": ["extract -> ok"]}
new = {"log": state["log"] + ["lookup -> ok"]}
print(len(state["log"]), len(new["log"]))
```

**Options:**
- A) 2 2
- B) 1 1
- C) 1 2
- D) 2 1

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `+` makes a new list and leaves the old one unchanged.
- **B)** Wrong: the new list has both entries.
- **C)** Correct: the old state keeps 1 entry, the update has 2.
- **D)** Wrong: the numbers are the other way round.

---

## <font color='blue'>Topic 3: Run Eight Complaints, Find the Failing Step from the Logs</font> `32 min`

> <font color='purple'>**Which step breaks when we run the whole inbox?**</font>

### <font color='green'>Example: test every message</font>

**Predict before running: What will happen?**

```python
runs, outs = [], []
for r in inbox.itertuples():
    o = workflow.invoke({"text": r.text, "log": []})
    outs.append(o)
    runs.append({"id": r.message_id, "id_ok": o["scooter_id"] == r.true_scooter_id, "issue_ok": o["issue"] == r.true_issue,
                 "decision": o["decision"], "verified": o["verified"]})
res = pd.DataFrame(runs)
print(res.to_string(index=False))
print("id right:", res["id_ok"].sum(), "| issue right:", res["issue_ok"].sum(), "| replies verified:", res["verified"].sum(), "of", len(res))
```

**Output**

```
id  id_ok  issue_ok            decision  verified
M1   True      True free battery repair      True
M2   True      True         paid repair     False
M3   True      True         free repair     False
M4   True      True paid battery repair     False
M5   True      True         paid repair     False
M6   True      True free battery repair      True
M7   True      True         paid repair     False
M8   True      True free battery repair      True
id right: 8 | issue right: 8 | replies verified: 3 of 8
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Compare each step's result with the known answers in the test file.
- Extraction is perfect: 8 of 8 IDs, including "zs1015" and "ZS 1101", and 8 of 8 issues. The lookup and decide steps are code, so they are right when their inputs are.
- Only 3 of 8 replies passed the check. The weak step is the draft.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: the writing step failed, not the reading step. Most learners expect extraction to be the problem.

### <font color='green'>Extending it: read the failed replies</font>

```python
for o, r in zip(outs, runs):
    if not r["verified"]:
        print(r["id"], "|", o["decision"], "|", o["reply"][:140].replace("\n", " "))
```

**Output**

```
M2 | paid repair | The brakes on your ZS1007 model car have started making a loud squeaking noise while you're stopping. We understand that this is concerning 
M3 | free repair | I'm sorry to hear that you're having trouble connecting your scooter to the app. I'll do everything in my power to assist you with resolving
M4 | paid battery repair | I'm sorry to hear that your battery isn't holding its charge anymore. We'll do our best to assist you with the issue and get it resolved as 
M5 | paid repair | The charger is faulty and needs to be replaced immediately. Please pay for the repair service as promised.
M7 | paid repair | The customer's vehicle has experienced a problem with their front brakes feeling loose after the most recent service. We will investigate fu
```

#### <font color='#c2410c'>Code Explanation</font>

- The check was right to fail these:
  - **M3, M4, M7** never state the decision.
  - **M2** calls the scooter a "car", and its full reply says repairs "will be covered under our warranty", the opposite of "paid".
  - **M5** says "pay", which is close, but invents "the charger is faulty" and "as promised".
- Correct facts went in, wrong replies came out. The model gets the decision as a hint, but doesn't reliably say it.

| Step | Correct | Verdict |
|:--|:-:|:--|
| extract (LLM) | 8 of 8 | fine |
| lookup, decide (code) | 8 of 8 | fine |
| draft (LLM) | 3 of 8 | **fix this step** |
| verify (code) | caught all 5 | doing its job |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
log = ["extract -> {'scooter_id': 'ZS1015'}", "lookup -> ok", "decide -> paid battery repair", "draft -> done", "verify -> False"]
print([s.split(" -> ")[0] for s in log if s.endswith("False")])
```

**Options:**
- A) ['draft']
- B) ['verify']
- C) ['verify -> False']
- D) []

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the draft line ends with "done".
- **B)** Correct: only the verify line ends with "False", and `split(" -> ")[0]` keeps the step name. The failure shows at verify, but the cause is the step before it.
- **C)** Wrong: the split keeps only the part before the arrow.
- **D)** Wrong: one line matches.

---

## <font color='blue'>Topic 4: Fix One Step, Re-Test, and Read What Is Still Wrong</font> `22 min`

> <font color='purple'>**If the model won't state the decision reliably, who should?**</font>

### <font color='green'>Example: the decision in fixed words</font>

```python
SAY = {"free battery repair": "Your battery repair is free under warranty.", "paid battery repair": "Your battery warranty has ended, so this repair will be charged.",
       "free repair": "This repair is free under warranty.", "paid repair": "Your warranty has ended, so this repair will be charged.",
       "send to human": "A service advisor will call you today."}
def draft2(state):
    opener = llm(f"Write one short sentence saying sorry to this customer for their {state['issue']} problem. Do not mention cost, warranty or repair.\nCustomer: {state['text']}", 40).split("\n")[0]
    return {"opener": opener, "reply": f"{opener} {SAY[state['decision']]} Please book a service slot in the ZipEV app.", "log": state["log"] + ["draft -> done"]}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** Code writes the decision sentence, word for word. It can't be left out or reversed.
- **Line 5** The model now writes only the apology, and is told not to mention cost or warranty.
- **Line 6** The reply is the model's apology + our fixed decision sentence + a next step.

### <font color='green'>Extending it: a stricter check, and rebuild</font>

```python
def verify2(state):
    clash = [w for w in ["free", "warranty", "charge", "pay", "cost"] if w in state["opener"].lower()]
    ok = SAY[state["decision"]] in state["reply"] and not clash
    return {"verified": ok, "log": state["log"] + [f"verify -> {ok} {clash}"]}
workflow2 = build([("extract", extract), ("lookup", lookup), ("decide", decide), ("draft", draft2), ("verify", verify2)])
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The apology must not talk about money or warranty, where it could contradict the decision.
- **Line 5** Only the draft and verify steps changed. `build` re-chains the same five slots.

### <font color='green'>Extending it: re-test everything</font>

**Predict before running: What will happen?**

```python
runs2, outs2 = [], []
for r in inbox.itertuples():
    o = workflow2.invoke({"text": r.text, "log": []})
    outs2.append(o)
    runs2.append({"id": r.message_id, "decision": o["decision"], "verified": o["verified"], "verify_log": o["log"][-1]})
print(pd.DataFrame(runs2).to_string(index=False))
```

**Output**

```
id            decision  verified                 verify_log
M1 free battery repair      True          verify -> True []
M2         paid repair      True          verify -> True []
M3         free repair      True          verify -> True []
M4 paid battery repair     False verify -> False ['charge']
M5         paid repair     False verify -> False ['charge']
M6 free battery repair      True          verify -> True []
M7         paid repair      True          verify -> True []
M8 free battery repair      True          verify -> True []
```

#### <font color='#c2410c'>Code Explanation</font>

- 6 of 8 now pass, up from 3.
- M4 and M5 fail on the word "charge". Those owners wrote about battery charge and charging, so the apology repeats their problem. These are **false alarms**: the check is now too strict for charging complaints. The next fix would be to check for "charged" or "charge you", not "charge". Until then, they go to a person, which is safe.

### <font color='green'>Extending it: read two passing replies</font>

```python
for o in outs2[1:3]:
    print(o["reply"])
```

**Output**

```
I'm truly sorry to hear about the issue with your brakes on the ZS1007 and appreciate you bringing it to our attention. Please let me know if there's anything we can do Your warranty has ended, so this repair will be charged. Please book a service slot in the ZipEV app.
I'm truly sorry that you're experiencing issues with your app and scooter. Please let me know if there's anything I can assist you with. This repair is free under warranty. Please book a service slot in the ZipEV app.
```

#### <font color='#c2410c'>Code Explanation</font>

- The decisions are now always right and always stated.
- The first apology was cut off by the 40-token limit ("anything we can do" with no full stop). A passing check doesn't mean a polished reply: read samples after every change.

| Debugging habit | In this session |
|:--|:--|
| Log every step's result | `log` in the state |
| Test each step against known answers | `id_ok`, `issue_ok` |
| Fix one step at a time, then re-test all | only draft and verify changed |
| Move exact facts from LLM to code | the decision sentence |
| Check for false alarms as well as misses | the "charge" problem |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
SAY_Q = {"free": "It is free.", "paid": "It will be charged."}
reply = "Sorry for the trouble. " + SAY_Q["paid"]
print(SAY_Q["paid"] in reply, "free" in reply)
```

**Options:**
- A) True True
- B) False False
- C) False True
- D) True False

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: "free" does not appear in this reply.
- **B)** Wrong: the paid sentence was added to the reply word for word.
- **C)** Wrong: the values are the other way round.
- **D)** Correct: the fixed sentence is present, and no clashing word is.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Is the workflow ready for ZipEV's service desk?**</font>

### <font color='green'>Outcome</font>

| | First version | After one fix |
|:--|:-:|:-:|
| Scooter ID and issue read correctly | 8 of 8 | 8 of 8 |
| Correct decision (code) | 8 of 8 | 8 of 8 |
| Reply states the decision correctly | 3 of 8 | 8 of 8 |
| Passed the automatic check | 3 of 8 | 6 of 8 (2 false alarms sent to a person) |
| Still to fix | — | the "charge" check; apologies cut off mid-sentence |

> <font color='green'>**Therefore,**</font> splitting the job into five steps showed that reading the message and applying the rule were reliable, and writing the reply was not. Logging each step pointed straight to that step. Moving the decision sentence into code made every decision correct, and a re-test of all eight messages showed the next problem: a check that is too strict. A multi-step workflow is built the same way it is debugged: one step at a time.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Designing a multi-step workflow | List the steps, decide which need an LLM and which need code, and add a check at the end. |
| Breaking a goal into executable steps | Each step is a node that reads the shared state and adds its own result. |
| Chaining tools and reasoning | LangGraph's `StateGraph` connects the nodes; code passes the LLM's output to the lookup, rule and template. |
| Testing and debugging | Log every step, test against known answers, fix one step, re-test everything, and read samples. |
| **Practical value** | You can build a service workflow whose failures point to one step you can fix. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
