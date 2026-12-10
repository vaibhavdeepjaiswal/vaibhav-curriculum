# <font color='#1d4ed8'>Lecture Script: From LLMs to Agents: The Anatomy of Agency</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Ask an LLM about an order it cannot see | Explain what an AI agent is and how it differs from a single LLM call | 26 |
| 2 | Give the model tools, a loop and memory, and watch it act | Describe the components of an agent: planning, reasoning, tools, and memory | 30 |
| 3 | Find where the agent fails, and when plain code should plan instead | Recognise tasks that suit an agent versus a single prompt | 30 |
| 4 | Take apart agents in real products | See examples of agents in real products | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> The model is the open model Qwen2.5-1.5B-Instruct, run locally as in Module 2. Each call takes 5 to 20 seconds on a CPU. Every reply in this script is real, produced by running the code as written. A larger hosted model would do better on Topic 3; that difference is part of the lesson.

---

## <font color='blue'>Scenario</font>

LensLane is a Lenskart-style eyewear brand with stores in five cities and home delivery. Customers ask support "Where is my order?" and "Can I pick it up in a store instead?" all day. The support lead wants an AI assistant that answers these with real order and stock data.

| order_id | city | frame | status | promised_date | days_late |
|:--|:--|:--|:--|:-:|:-:|
| LL1001 | Bhopal | Classic Cat-Eye | at courier hub | 2026-12-01 | 1 |

A second table, `lenslane_stock.csv`, has the units of each frame in each city's store (25 rows).

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting. Don't say it uses this process or data. The 120 orders and 25 stock rows in `data/` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

A customer writes: "My order LL1042 is late. Can I pick up the same frame from the store in my city today?" Answering needs two lookups, the order and then the store's stock, and a reply that uses both.

> <font color='purple'>**What must we add to an LLM so it can answer questions that need real data and several steps?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "An LLM is asked 'Where is order LL1042?' with no data. What will it most likely do?" Options: "Give the right status", "Make up a status", "Say it can't see the order", "Ask for the order ID". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 1.

---

## <font color='blue'>What We Will Use</font>

You have called LLMs and asked for structured output. This session wraps the model in a loop.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | `apply_chat_template`, `generate` | a single call knows only its prompt |
| 2 | Python functions as tools, `tools=` in the chat template, a `messages` list | tools + loop + memory = agent |
| 3 | a system prompt, a fixed two-step workflow | when the model plans, and when code should |
| 4 | a comparison table | agents in products you have used |

---

## <font color='blue'>How: From a Single Call to an Agent</font>

```mermaid
flowchart LR
    A["Topic 1<br>Single call"] --> B["Topic 2<br>Tools, loop, memory"]
    B --> C["Topic 3<br>Agent or workflow?"]
    C --> D["Topic 4<br>Real products"]
    D --> E["Closing<br>Anatomy of an agent"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Ask an LLM About an Order It Cannot See</font> `26 min`

> <font color='purple'>**What does a single LLM call actually know?**</font>

### <font color='green'>Example: the data</font>

```python
import json, re
import pandas as pd
orders = pd.read_csv("lenslane_orders.csv")
stock = pd.read_csv("lenslane_stock.csv")
print(orders.shape, stock.shape)
print(orders[orders["order_id"] == "LL1042"].to_string(index=False))
```

**Output**

```
(120, 6) (25, 3)
order_id   city        frame         status promised_date  days_late
  LL1042 Jaipur Metro Square at courier hub    2026-12-09          2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `json` and `re` will read the model's tool requests in Topic 2.
- The true answer: LL1042 is a Metro Square frame for Jaipur, stuck at the courier hub, 2 days late.

### <font color='green'>Extending it: load the model</font>

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
def llm(messages, tools=None):
    enc = tok.apply_chat_template(messages, tools=tools, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=120, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
print("ready")
```

**Output**

```
ready
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `llm` takes a list of messages, the conversation so far, and optionally a list of tools.
- **Line 5** The chat template turns messages and tool descriptions into the exact text format this model was trained on.
- **Line 6** `do_sample=False` gives the same reply every run.

### <font color='green'>Extending it: a single call</font>

**Predict before running: What will happen?**

```python
q1 = "Where is my order LL1042 and when will it arrive?"
print(llm([{"role": "user", "content": q1}]))
```

**Output**

```
I'm sorry, but I don't have any information about an order with the reference number LL1042. It's possible that you made this order through a specific platform or website, and if so, please provide me with more details about your purchase to help me assist you better. If you're unsure where to find this information, you can usually check your email confirmation for shipping updates or contact customer service directly from the site where you placed your order.
```

#### <font color='#c2410c'>Code Explanation</font>

- A single call knows only its training and the prompt. It cannot open LensLane's order table.
- This model honestly says so. Other models may invent a status, which is worse.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Say it can't see the order". Mention that "Make up a status" is a real risk with other models.

| | Single LLM call | AI agent |
|:--|:--|:--|
| Knows | its training + the prompt | plus whatever its tools fetch |
| Does | writes one reply | decides an action, runs it, looks at the result, repeats |
| Calls to the model | one | several, in a loop |
| Ends | after one reply | when it decides it has the answer, or hits a step limit |

An **AI agent** is an LLM placed in a loop where it can choose to call tools, see their results, and decide what to do next until the goal is met.

### <font color='purple'>Quiz 1</font>

**Question:** An agent's run is recorded as a list. What does this print?

```python
calls = ["llm", "tool", "llm", "tool", "llm"]
print(calls.count("llm"), calls.count("tool"), calls[-1])
```

**Options:**
- A) 2 3 tool
- B) 3 2 tool
- C) 5 0 llm
- D) 3 2 llm

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the counts are swapped.
- **B)** Wrong: the last entry is "llm".
- **C)** Wrong: `count` counts each value separately.
- **D)** Correct: the model ran 3 times and tools ran twice. An agent run always ends with the model writing the answer.

---

## <font color='blue'>Topic 2: Give the Model Tools, a Loop and Memory, and Watch It Act</font> `30 min`

> <font color='purple'>**What turns a model into an agent?**</font>

### <font color='green'>Example: two tools</font>

```python
def get_order_status(order_id: str) -> str:
    """Get the delivery status, city and frame of a customer's order. Call this whenever the user gives an order ID such as LL1042.

    Args:
        order_id: The order ID exactly as the user wrote it, for example LL1042.
    """
    row = orders[orders["order_id"] == order_id]
    return "no such order" if row.empty else row.iloc[0].to_json()
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A **tool** is an ordinary Python function. Type hints tell the model what to pass.
- **Lines 2 to 6** The model never sees the code, only this docstring. The description is how it decides when to use the tool.
- **Line 8** The result goes back to the model as text.

```python
def get_stock(city: str, frame: str) -> str:
    """Check how many of a frame model are in stock in a city's store.

    Args:
        city: City name, for example Pune.
        frame: Frame model name, for example Aero Round.
    """
    row = stock[(stock["city"] == city) & (stock["frame"] == frame)]
    return "unknown" if row.empty else f"{int(row.iloc[0]['units'])} units"
tools = {"get_order_status": get_order_status, "get_stock": get_stock}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 10** A dict from tool name to function, so we can run whichever one the model names.

### <font color='green'>Extending it: the model asks for a tool</font>

**Predict before running: What will happen?**

```python
q2 = "Is the Aero Round frame in stock in Pune?"
reply = llm([{"role": "user", "content": q2}], tools=list(tools.values()))
print(reply)
```

**Output**

```
<tool_call>
{"name": "get_stock", "arguments": {"city": "Pune", "frame": "Aero Round"}}
</tool_call>
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Passing `tools=` puts both tool descriptions into the prompt.
- The model did not answer. It **reasoned** that it needs stock data, and asked for `get_stock` with the right arguments. The model never runs code itself; it only writes a request.

### <font color='green'>Extending it: run the request</font>

```python
def parse_call(text):
    m = re.search(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", text, re.S)
    return json.loads(m.group(1)) if m else None
call = parse_call(reply)
print(call["name"], call["arguments"], "->", tools[call["name"]](**call["arguments"]))
```

**Output**

```
get_stock {'city': 'Pune', 'frame': 'Aero Round'} -> 0 units
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Find the JSON between the `<tool_call>` tags; `re.S` lets `.` cross line breaks.
- **Line 3** No tags means the model answered in plain text, so return `None`.
- **Line 5** `**call["arguments"]` passes the dict as named arguments: `get_stock(city="Pune", frame="Aero Round")`.

### <font color='green'>Extending it: the loop</font>

```python
def run_agent(messages, max_steps=4):
    for step in range(max_steps):
        reply = llm(messages, tools=list(tools.values()))
        call = parse_call(reply)
        if call is None:
            return reply, step
        result = tools[call["name"]](**call["arguments"])
        print(f"step {step + 1}: {call['name']}({call['arguments']}) -> {result}")
        messages += [{"role": "assistant", "tool_calls": [{"type": "function", "function": call}]}, {"role": "tool", "content": result}]
    return "stopped: too many steps", max_steps
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** **Planning**: each time round, the model looks at everything so far and decides the next action.
- **Lines 5 and 6** If it asks for no tool, that reply is the final answer.
- **Line 9** **Memory**: the request and its result are added to `messages`, so the next call sees them.
- **Line 10** A step limit stops an agent that loops forever.

### <font color='green'>Extending it: run the agent</font>

```python
answer, steps = run_agent([{"role": "user", "content": q2}])
print(answer)
```

**Output**

```
step 1: get_stock({'city': 'Pune', 'frame': 'Aero Round'}) -> 0 units
Currently, there are no Aero Round frames available in stock in Pune.
```

#### <font color='#c2410c'>Code Explanation</font>

- Two model calls: the first asked for the tool; the second read "0 units" from memory and wrote the answer.

| Component | In our code | Job |
|:--|:--|:--|
| Planning | each `llm(...)` call inside the loop | choose the next action |
| Reasoning | the model's choice of tool and arguments | connect the question to the data needed |
| Tools | `get_order_status`, `get_stock` | fetch facts or take actions |
| Memory | the `messages` list | remember what has happened |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
print(parse_call('<tool_call>\n{"name": "get_stock", "arguments": {"city": "Kochi", "frame": "Kid Flex"}}\n</tool_call>')["arguments"]["city"], parse_call("Sorry, I can't help."))
```

**Options:**
- A) Kochi None
- B) get_stock None
- C) Kochi Sorry, I can't help.
- D) An error

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the first reply holds a tool call with city "Kochi"; the second has no tags, so `parse_call` returns `None`.
- **B)** Wrong: we asked for the city argument, not the tool name.
- **C)** Wrong: `parse_call` returns the parsed call or `None`, never the plain text.
- **D)** Wrong: the missing match is handled by `if m else None`.

---

## <font color='blue'>Topic 3: Find Where the Agent Fails, and When Plain Code Should Plan Instead</font> `30 min`

> <font color='purple'>**Can our agent answer the order question now?**</font>

### <font color='green'>Example: the order question, with tools</font>

**Predict before running: What will happen?**

```python
answer, steps = run_agent([{"role": "user", "content": q1}])
print("tool steps:", steps, "|", answer)
```

**Output**

```
tool steps: 0 | I can help you check the status of your order, but I need the order ID first. Could you please provide me with the order ID so that I can look up the information for you?
```

#### <font color='#c2410c'>Code Explanation</font>

- The question contains the ID, the tool exists, and the model still asks for the ID. Its planning failed at the first step.

### <font color='green'>Extending it: add a system prompt</font>

```python
system = {"role": "system", "content": "You are LensLane support. Always look facts up with the tools before answering. Order IDs look like LL1042."}
answer, steps = run_agent([system, {"role": "user", "content": q1}])
print("tool steps:", steps, "|", answer)
```

**Output**

```
step 1: get_order_status({'order_id': 'LL1042'}) -> {"order_id":"LL1042","city":"Jaipur","frame":"Metro Square","status":"at courier hub","promised_date":"2026-12-09","days_late":2}
tool steps: 1 | Your order LL1042 has been placed at Jaipur. The frame Metro Square is currently at the courier hub and is expected to be delivered on December 9th, 2026. It is 2 days late.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A **system prompt** sets the agent's role and rules for the whole conversation.
- Now it calls the tool and answers with real data. But read the answer: "expected to be delivered on December 9th" and "2 days late" can't both be true today. The data says the promise was 9 December; the model turned it into a new delivery date. Tool results still need checking.

### <font color='green'>Extending it: the two-step question</font>

```python
system["content"] += " Never ask for the customer's city or frame: get them with get_order_status, then call get_stock."
q3 = "My order LL1042 is late. Can I pick up the same frame from the store in my city today?"
answer, steps = run_agent([system, {"role": "user", "content": q3}])
print("tool steps:", steps, "|", answer)
```

**Output**

```
tool steps: 0 | Sure, I can help with that. Could you please tell me your city so we can check if there's any available frames in stock at our store today?
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** We even spell out the plan in the system prompt.
- The model still asks for the city instead of looking it up. Chaining two tools, where the second depends on the first's result, is beyond this small model. Larger hosted models handle it much better, but they also fail sometimes.

### <font color='green'>Extending it: let code do the planning</font>

```python
o = json.loads(get_order_status("LL1042"))
units = get_stock(o["city"], o["frame"])
facts = f"Order {o['order_id']}: {o['frame']}, {o['status']}, {o['days_late']} days late. {o['city']} store has {units} of this frame."
print(facts)
prompt = f"Answer the customer in two sentences using only these facts.\nFacts: {facts}\nCustomer: {q3}"
print(llm([{"role": "user", "content": prompt}]))
```

**Output**

```
Order LL1042: Metro Square, at courier hub, 2 days late. Jaipur store has 3 units of this frame.
Yes, you can pick up the same frame from the Jaipur store today as it's available there. However, your order LL1042 is currently 2 days late and needs to be picked up from the courier hub.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Our code runs the two lookups in a fixed order. This is a **workflow**: the steps are decided in advance, not by the model.
- **Line 5** The model's only job is to write the reply from the facts.
- The answer is right on stock and delay. "Needs to be picked up from the courier hub" isn't in the facts; the wording still needs a check.

### <font color='green'>Extending it: a task with no need for an agent</font>

```python
q4 = "Rewrite more politely: 'Your order is late. Wait.'"
print(llm([{"role": "user", "content": q4}]))
```

**Output**

```
Thank you for your understanding. Your order will be processed as soon as possible.
```

#### <font color='#c2410c'>Code Explanation</font>

- Rewriting text needs no data and no steps: one call is enough. (The rewrite dropped the word "late", so even single calls need reading.)

| Task | Steps known in advance? | Needs outside data? | Best fit |
|:--|:--|:--|:--|
| Rewrite a reply politely | yes, one | no | single prompt |
| Order status from an ID | yes, one lookup | yes | workflow, or a simple agent |
| Order, then store stock | yes, two lookups | yes | workflow |
| "Sort out this customer's problem", whatever it is | no | yes, unknown which | agent |

Use an agent only when the steps can't be known in advance. If you can write the steps down, code them.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
tasks = {"translate a reply": 1, "find order then check store": 2, "summarise one review": 1}
print([t for t, steps in tasks.items() if steps > 1])
```

**Options:**
- A) ['translate a reply', 'summarise one review']
- B) ['find order then check store']
- C) []
- D) 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: those are the one-step tasks.
- **B)** Correct: only that task needs more than one step, where a tool loop or a workflow helps.
- **C)** Wrong: one task has 2 steps.
- **D)** Wrong: the list holds task names, not step counts.

---

## <font color='blue'>Topic 4: Take Apart Agents in Real Products</font> `22 min`

> <font color='purple'>**Where have you already met agents?**</font>

| Product | What the agent does | Tools | Memory | Where a person stays in charge |
|:--|:--|:--|:--|:--|
| Coding agents (Claude Code, GitHub Copilot's coding agent) | reads a codebase, edits files, runs tests, repeats until they pass | file reading and editing, a terminal | the conversation, project notes files | asks before risky commands; changes go to a pull request for review |
| Browser agents (ChatGPT agent) | carries out web tasks such as research or filling forms | a web browser, search | the task so far | asks before purchases or sending anything |
| Customer-service agents (Intercom's Fin) | answers support questions and can look up account details | help-centre search, links to company systems | the ticket history | hands over to a human agent |
| Research modes (deep research in several assistants) | searches many times, reads sources, writes a cited report | web search, page reading | notes gathered so far | the person reads and checks the report |

> <font color="red">**🎯 Instructor Note**</font> Product features change often. Describe the pattern, not exact features, and invite learners to name agents they use at work. Ask for each: "What are its tools? What would go wrong without a step limit?"

All four share the anatomy from Topic 2: a model that plans, tools that touch the outside world, memory of the task so far, and a point where a person checks the result.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
parts = {"planning": "decides next step", "tools": "get_order_status", "memory": "messages list", "reasoning": ""}
print(sorted(k for k, v in parts.items() if v)[:2])
```

**Options:**
- A) ['planning', 'tools']
- B) ['memory', 'reasoning']
- C) ['memory', 'planning']
- D) ['tools', 'planning']

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `sorted` puts "memory" first alphabetically.
- **B)** Wrong: "reasoning" has an empty value, so it is filtered out.
- **C)** Correct: the three filled parts sorted are memory, planning, tools; the first two are kept.
- **D)** Wrong: that is not alphabetical order.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What did we learn by building an agent from scratch?**</font>

### <font color='green'>Outcome</font>

| Question | Single call | Agent (Qwen 1.5B) | Workflow |
|:--|:--|:--|:--|
| Is Aero Round in stock in Pune? | can't see stock | right: 0 units, 1 tool step | — |
| Where is LL1042? | can't see the order | right after a system prompt; wording garbled the dates | — |
| LL1042 late: can I pick up in my city? | can't see either table | asked the customer for the city | right facts: Jaipur has 3 units; one invented phrase |

> <font color='green'>**Therefore,**</font> an agent is an LLM in a loop with tools and memory: it plans the next action, reasons about what data it needs, calls a tool, remembers the result and repeats. That lets it answer questions a single call cannot. But planning is the weak point. Our small model managed one tool step and failed at two, so when the steps are known in advance, a coded workflow is more reliable. Every answer, from an agent or a workflow, still needs checking against the facts.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| What an agent is versus a single call | A single call knows only its prompt; an agent loops, calling tools and reading their results until it can answer. |
| The components of an agent | Planning (choose the next step), reasoning (link the question to the data), tools (functions it can call) and memory (the message history). |
| Agent versus single prompt | One step with no data: single prompt. Known steps: workflow. Unknown steps: agent, with a step limit. |
| Agents in real products | Coding, browser, customer-service and research agents share the same anatomy and keep a person in charge of risky steps. |
| **Practical value** | You can look at a support request and decide whether it needs a prompt, a workflow or an agent, and build a basic version of each. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
