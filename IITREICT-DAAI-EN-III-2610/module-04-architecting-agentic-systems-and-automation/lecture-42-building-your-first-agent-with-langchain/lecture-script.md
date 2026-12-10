# <font color='#1d4ed8'>Lecture Script: Building Your First Agent with LangChain</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn Python functions into LangChain tools and meet the model interface | Explain what LangChain provides for building agents | 28 |
| 2 | Build an HR assistant agent in one call | Build a simple agent with LangChain | 26 |
| 3 | Read the agent's message history to see each decision | Trace how the agent decides what to do | 28 |
| 4 | Write five test questions and score the agent | Test the agent on a basic task | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Last session we wrote the agent loop by hand. Today LangChain (version 1.5) provides it. The model is still local Qwen2.5-1.5B-Instruct, wrapped as a LangChain chat model in `data/local_qwen.py` so no API key is needed. Every reply below is real. Install with `pip install langchain` and run the notebook from the `data` folder.

---

## <font color='blue'>Scenario</font>

PeopleDesk is a Darwinbox-style HR platform used by a company with offices in five cities. Employees keep asking HR "How much leave do I have left?" and "Which days are holidays next month?" HR wants an assistant that answers from the real records.

| employee_id | city | team | earned_leave_left | sick_leave_left |
|:--|:--|:--|:-:|:-:|
| E1001 | Gurugram | Operations | 1 | 5 |

A second table, `peopledesk_holidays.csv`, lists each city's office holidays for December 2026 and January 2027 (19 rows).

> <font color="red">**🎯 Instructor Note**</font> Darwinbox is only the setting. Don't say it uses this process or data. The 120 employees and the holiday list are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Our hand-written loop from last session worked, but every new agent would need the same plumbing: tool descriptions, parsing tool calls, running them, keeping the message history and stopping. And we had no way to know how often the agent gives the right answer.

> <font color='purple'>**How do we build an agent quickly with a framework, see what it decides, and check that it works?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "If an agent answers 5 test questions and an automatic check passes 4, what is its real accuracy?" Options: "Exactly 80%", "At least 80%", "At most 80%", "Can't tell without reading the answers". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 4.

---

## <font color='blue'>What We Will Use</font>

You built tools, a loop and memory by hand. LangChain gives each one a ready-made piece.

| Topic | Tools | What LangChain provides |
|:-:|:--|:--|
| 1 | `@tool`, `.invoke()`, a chat model | tool schemas from docstrings; one interface for any model |
| 2 | `create_agent` | the whole loop: call model, run tools, repeat, stop |
| 3 | `result["messages"]` | the full history of every step |
| 4 | a list of test questions, pandas | (nothing: testing is your job) |

---

## <font color='blue'>How: From Functions to a Tested Agent</font>

```mermaid
flowchart LR
    A["Topic 1<br>Tools and model"] --> B["Topic 2<br>create_agent"]
    B --> C["Topic 3<br>Trace"]
    C --> D["Topic 4<br>Test"]
    D --> E["Closing<br>Ready for HR?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn Python Functions into LangChain Tools and Meet the Model Interface</font> `28 min`

> <font color='purple'>**What does LangChain do for us before the agent even starts?**</font>

### <font color='green'>Example: the data</font>

```python
import pandas as pd
emp = pd.read_csv("peopledesk_employees.csv")
hol = pd.read_csv("peopledesk_holidays.csv")
print(emp.shape, hol.shape)
print(emp[emp["employee_id"] == "E1042"].to_string(index=False))
```

**Output**

```
(120, 5) (19, 3)
employee_id city    team  earned_leave_left  sick_leave_left
      E1042 Pune Support                  9                2
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Our test employee: E1042 in Pune has 9 earned and 2 sick days left.

### <font color='green'>Extending it: a function becomes a tool</font>

**Predict before running: What will happen?**

```python
from langchain.tools import tool
@tool
def get_leave_balance(employee_id: str) -> str:
    """Get how many earned and sick leave days an employee has left. Use it whenever an employee ID like E1042 is given."""
    row = emp[emp["employee_id"] == employee_id]
    if row.empty:
        return "no such employee"
    r = row.iloc[0]
    return f"{r['earned_leave_left']} earned, {r['sick_leave_left']} sick days left; city {r['city']}"
print(get_leave_balance.name, "|", get_leave_balance.args)
```

**Output**

```
get_leave_balance | {'employee_id': {'title': 'Employee Id', 'type': 'string'}}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `@tool` wraps the function. LangChain reads the name, the docstring and the type hints and builds the description the model sees. Last session we relied on the chat template to do this.
- **Line 10** `.args` is the schema built from `employee_id: str`.
- The result also includes the city, which will matter in Topic 3.

### <font color='green'>Extending it: a second tool, called directly</font>

```python
@tool
def get_holidays(city: str, month: str) -> str:
    """List the office holidays in a city for a month written as YYYY-MM, for example 2027-01."""
    h = hol[(hol["city"] == city) & hol["date"].str.startswith(month)]
    return "none" if h.empty else "; ".join(h["date"] + " " + h["holiday"])
print(get_holidays.invoke({"city": "Chennai", "month": "2027-01"}))
```

**Output**

```
2027-01-01 New Year; 2027-01-15 Pongal; 2027-01-26 Republic Day
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The docstring states the month format, so the model knows to send "2027-01", not "January".
- **Line 6** Tools are called with `.invoke({...})`, a dict of arguments. Test every tool by hand before an agent uses it.

### <font color='green'>Extending it: the model interface</font>

```python
from local_qwen import LocalQwen
model = LocalQwen()
reply = model.invoke("In one short sentence: what is an HR policy?")
print(type(reply).__name__, "|", reply.content)
```

**Output**

```
AIMessage | An HR policy refers to the set of rules and guidelines established by an organization for managing human resources.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `LocalQwen` is our small wrapper around the local model, following LangChain's chat-model interface.
- **Line 3** Every LangChain chat model has the same `.invoke()`. The reply is an `AIMessage`; its text is in `.content`.

> <font color="red">**🎯 Instructor Note**</font> With an API key, the only change is the model line, for example `from langchain.chat_models import init_chat_model` and `model = init_chat_model("anthropic:claude-sonnet-5-5")` after `pip install langchain-anthropic`. That one interface for many providers is a main reason teams use LangChain.

| LangChain piece | Replaces in our hand-written agent |
|:--|:--|
| `@tool` | writing tool descriptions and schemas |
| chat model `.invoke()` | the `llm()` function and the chat template |
| `create_agent` (next) | the `run_agent` loop, tool-call parsing and step limit |
| `messages` in the result | our `memory` list |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
from langchain.tools import tool
@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
print(add.name, add.invoke({"a": 2, "b": 3}))
```

**Options:**
- A) add 5
- B) Add two numbers. 5
- C) add {'a': 2, 'b': 3}
- D) An error, because tools must return text

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the tool's name is the function name, and `.invoke` runs it with the arguments.
- **B)** Wrong: that is the description, not the name.
- **C)** Wrong: `.invoke` returns the result, not the input.
- **D)** Wrong: a tool can return any value; it is turned into text when sent to the model.

---

## <font color='blue'>Topic 2: Build an HR Assistant Agent in One Call</font> `26 min`

> <font color='purple'>**How much code does a working agent need with LangChain?**</font>

### <font color='green'>Example: create and run the agent</font>

**Predict before running: What will happen?**

```python
from langchain.agents import create_agent
agent = create_agent(model, tools=[get_leave_balance, get_holidays],
                     system_prompt="You are PeopleDesk, an HR assistant. Always use the tools to look facts up. Answer in one or two sentences.")
result = agent.invoke({"messages": [{"role": "user", "content": "How many earned leave days does E1042 have left?"}]})
print(result["messages"][-1].content)
```

**Output**

```
Employee E1042 has 9 earned leave days and 2 sick leave days left until their next vacation period. The office holidays in Pune this month are listed above.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 3** `create_agent` takes the model, the tools and a system prompt, and returns a ready agent. The loop from last session is inside it.
- **Line 4** The input is a dict with a list of messages, the same format as a chat.
- **Line 5** The last message is the final answer.
- The numbers are right: 9 earned, 2 sick. But "until their next vacation period" and "holidays ... listed above" are made up. Nothing was listed. A working agent can still add words the data doesn't support.

### <font color='green'>Extending it: a different question, same agent</font>

```python
result2 = agent.invoke({"messages": [{"role": "user", "content": "Which days are office holidays in Chennai in 2027-01?"}]})
print(result2["messages"][-1].content)
```

**Output**

```
The office holidays in Chennai in January 2027 are: New Year on January 1st, Pongal on January 15th, and Republic Day on January 26th.
```

#### <font color='#c2410c'>Code Explanation</font>

- The agent picked the other tool by itself and gave the three correct holidays. We wrote no `if` to choose between tools: the model chose from the descriptions.

### <font color='purple'>Quiz 2</font>

**Question:** An agent's input is a list of messages. What does this print?

```python
msgs = [{"role": "user", "content": "hi"}, {"role": "assistant", "content": "hello"}]
print(len(msgs), msgs[-1]["content"])
```

**Options:**
- A) 1 hi
- B) 2 hi
- C) 2 hello
- D) 2 assistant

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: there are two messages.
- **B)** Wrong: `[-1]` is the last message, the assistant's.
- **C)** Correct: two messages, and the last one's content is "hello". This is why `result["messages"][-1]` is the final answer.
- **D)** Wrong: we asked for `content`, not `role`.

---

## <font color='blue'>Topic 3: Read the Agent's Message History to See Each Decision</font> `28 min`

> <font color='purple'>**What did the agent actually do between the question and the answer?**</font>

### <font color='green'>Example: a trace function</font>

**Predict before running: What will happen?**

```python
def trace(result):
    for m in result["messages"]:
        if m.type == "ai" and m.tool_calls:
            print("AI asks  :", [(c["name"], c["args"]) for c in m.tool_calls])
        else:
            print(f"{m.type:<9}:", str(m.content)[:110])
trace(result)
```

**Output**

```
human    : How many earned leave days does E1042 have left?
AI asks  : [('get_leave_balance', {'employee_id': 'E1042'})]
tool     : 9 earned, 2 sick days left; city Pune
ai       : Employee E1042 has 9 earned leave days and 2 sick leave days left until their next vacation period. The office
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `result["messages"]` holds every message: the question, each tool request, each tool result and the answer.
- **Line 3** An AI message with `tool_calls` is a decision to use a tool; one without is the answer.
- **Line 6** `:<9` pads the type to 9 characters so the lines line up; `[:110]` cuts long text.
- Read it as a story: the employee asked, the model chose `get_leave_balance` with "E1042", the tool returned the facts, the model wrote the answer. The invented "holidays listed above" came after the tool; the data never said it.

### <font color='green'>Extending it: trace the second question</font>

```python
trace(result2)
```

**Output**

```
human    : Which days are office holidays in Chennai in 2027-01?
AI asks  : [('get_holidays', {'city': 'Chennai', 'month': '2027-01'})]
tool     : 2027-01-01 New Year; 2027-01-15 Pongal; 2027-01-26 Republic Day
ai       : The office holidays in Chennai in January 2027 are: New Year on January 1st, Pongal on January 15th, and Repub
```

#### <font color='#c2410c'>Code Explanation</font>

- The model copied "Chennai" and "2027-01" from the question into the right arguments.

### <font color='green'>Extending it: a question that needs two tools</font>

```python
result3 = agent.invoke({"messages": [{"role": "user", "content": "I am E1042. Which office holidays are there in my city in 2027-01?"}]})
trace(result3)
```

**Output**

```
human    : I am E1042. Which office holidays are there in my city in 2027-01?
AI asks  : [('get_holidays', {'city': 'my_city', 'month': '2027-01'})]
tool     : none
ai       : I'm sorry, but I don't have information on specific office holidays for your city in January 2027. You might w
```

#### <font color='#c2410c'>Code Explanation</font>

- The right plan was: call `get_leave_balance("E1042")` to learn the city (Pune), then `get_holidays("Pune", "2027-01")`.
- The model skipped the first step and sent the words "my_city" as a city. The tool found nothing, and the model apologised.
- Without the trace, we would only see "I don't have information" and might blame the data. The trace shows the real fault: a planning mistake at the first decision.

| Trace shows | Likely fix |
|:--|:--|
| wrong tool chosen | clearer tool descriptions |
| right tool, wrong arguments | describe the argument format in the docstring |
| a needed step skipped | a stronger model, or a coded workflow for that question |
| right tool result, wrong final answer | tell the model to use only tool results; check answers |

### <font color='purple'>Quiz 3</font>

**Question:** A trace records message types in order. What does this print?

```python
kinds = ["human", "ai", "tool", "ai"]
print(kinds.count("ai") - 1, kinds.index("tool"))
```

**Options:**
- A) 2 3
- B) 1 2
- C) 1 3
- D) 2 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: there are two "ai" messages, so the count minus 1 is 1; and the "tool" index is 2.
- **B)** Correct: one AI message before the last was a tool request, and the tool result sits at index 2.
- **C)** Wrong: list indexes start at 0, so "tool" is at 2.
- **D)** Wrong: subtract 1 from the count of 2.

---

## <font color='blue'>Topic 4: Write Five Test Questions and Score the Agent</font> `26 min`

> <font color='purple'>**How do we know the agent is ready for employees?**</font>

### <font color='green'>Example: test cases</font>

```python
tests = [("How many earned leave days does E1107 have left?", str(emp.set_index("employee_id").loc["E1107", "earned_leave_left"])),
         ("How many sick leave days does E1042 have left?", "2"),
         ("Which days are office holidays in Kolkata in 2027-01?", "Netaji"),
         ("Is 2026-12-25 an office holiday in Pune?", "Christmas"),
         ("How many earned leave days does E9999 have left?", "no such")]
for q, expect in tests:
    print(expect, "|", q)
```

**Output**

```
9 | How many earned leave days does E1107 have left?
2 | How many sick leave days does E1042 have left?
Netaji | Which days are office holidays in Kolkata in 2027-01?
Christmas | Is 2026-12-25 an office holiday in Pune?
no such | How many earned leave days does E9999 have left?
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The expected answer comes from the data, not typed by hand, so the test stays right if the data changes.
- **Line 5** One test asks about an employee who doesn't exist. Good tests include cases that should fail gracefully.

### <font color='green'>Extending it: run every test</font>

**Predict before running: What will happen?**

```python
rows = []
for q, expect in tests:
    out = agent.invoke({"messages": [{"role": "user", "content": q}]})
    msgs = out["messages"]
    calls = sum(len(m.tool_calls) for m in msgs if m.type == "ai")
    answer = msgs[-1].content
    rows.append({"expect": expect, "tool_calls": calls, "passed": expect.lower() in answer.lower(), "answer": answer[:70]})
print(pd.DataFrame(rows).to_string(index=False))
```

**Output**

```
   expect  tool_calls  passed                                                                 answer
        9           1    True Employee E1107 has 9 earned leave days and 4 sick leave days left unti
        2           1    True Employee E1042 has 2 sick leave days left in Pune. They still have 9 e
   Netaji           1    True The office holidays in Kolkata in January 2027 are: New Year on Januar
Christmas           1    True         Yes, 2026-12-25 is an office holiday in Pune called Christmas.
  no such           1   False The employee with ID E9999 does not exist. Please check the ID and try
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Count tool calls in each run. Each test needed exactly one, and each run made one.
- **Line 7** The check: does the expected text appear in the answer? Case is ignored.

### <font color='green'>Extending it: the score, and what it hides</font>

```python
print("passed", sum(r["passed"] for r in rows), "of", len(rows))
```

**Output**

```
passed 4 of 5
```

#### <font color='#c2410c'>Code Explanation</font>

- Read the answers, not just the score:
  - The "failed" test is actually right: "does not exist" means the same as "no such employee". The check was too strict.
  - The first test passes because "9" appears, but a check for one digit would also pass "19" or "E1009". The check is too loose.
- So the real accuracy is 5 of 5 on these questions, and the test needs fixing in both directions. Five easy questions also miss the two-tool failure from Topic 3.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Can't tell without reading the answers". Then ask learners to add the Topic 3 question as test 6 and predict its result.

| Testing habit | Why |
|:--|:--|
| Expected answers computed from the data | tests stay correct when data changes |
| Include "should fail" cases | an unknown ID must not get a made-up answer |
| Include multi-step questions | that is where agents break |
| Read every failing and passing answer | string checks can be too strict and too loose |
| Re-run tests after any change to prompt, tools or model | a fix for one question can break another |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
res = [True, False, True, True]
print(sum(res), f"{sum(res) / len(res):.0%}")
```

**Options:**
- A) 4 100%
- B) 3 0.75
- C) 3 75%
- D) 1 25%

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `False` counts as 0.
- **B)** Wrong: the `:.0%` format shows a percentage, not a decimal.
- **C)** Correct: three passes out of four is 75%.
- **D)** Wrong: that counts the failures.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Is PeopleDesk's assistant ready for employees?**</font>

### <font color='green'>Outcome</font>

| Question type | Result | Evidence |
|:--|:--|:--|
| Leave balance for an ID | right numbers, sometimes extra invented words | Topic 2 answer, trace |
| Holidays for a named city | right | Topic 2 and test 3 |
| Unknown employee | handled correctly | test 5 |
| Holidays in "my city" (needs two tools) | wrong: sent "my_city" as a city | Topic 3 trace |
| Automatic score | 4 of 5, really 5 of 5; checks need fixing | Topic 4 |

> <font color='green'>**Therefore,**</font> LangChain gave us tools from docstrings, one model interface and a complete agent loop in a single `create_agent` call. The trace showed every decision, including the planning mistake on the two-tool question. The tests showed the agent is reliable for single-lookup questions but not yet for two-step ones. They also showed that the tests themselves need care. Next step: add two-step questions to the tests, then fix them with a stronger model or a coded step.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| What LangChain provides | `@tool` builds tool schemas from docstrings, chat models share one `.invoke()`, and `create_agent` runs the loop. |
| A simple LangChain agent | `create_agent(model, tools=[...], system_prompt=...)` then `agent.invoke({"messages": [...]})`. |
| Tracing decisions | `result["messages"]` shows each tool request, its arguments, the tool result and the answer. |
| Testing the agent | Data-based expected answers, failure cases, multi-step cases, and reading the answers behind the score. |
| **Practical value** | You can build, inspect and test a working assistant in under 30 lines. You can also tell HR exactly which questions it can be trusted with. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
