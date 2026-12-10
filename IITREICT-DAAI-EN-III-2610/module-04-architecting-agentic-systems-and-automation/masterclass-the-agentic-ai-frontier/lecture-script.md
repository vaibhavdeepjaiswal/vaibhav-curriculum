# <font color='#1d4ed8'>Lecture Script: MasterClass: The Agentic AI Frontier</font>

---

## <font color='blue'>Agenda</font>

This masterclass runs for 90 minutes. It has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Build the smallest agent loop, then map the frameworks that do it at scale | Map the wider agent-framework ecosystem, including LangChain, CrewAI, and AutoGen | 20 |
| 2 | Turn a vague automation goal into a task plan with order and done-checks | Explain goal-oriented design: applying project-management logic to automation goals | 22 |
| 3 | Measure why long, many-agent tasks fail and what they cost | Describe where multi-agent automation is heading and its current limits | 20 |
| 4 | Put a human gate and an audit log on an agent that moves money | Recognise responsible-use considerations for autonomous systems | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> This masterclass is a preview of Module 4. Keep the code light: plain Python stands in for the LLM, so learners see the structure of an agent without installing a framework. They build real agents from the next session.

---

## <font color='blue'>Scenario</font>

FeastNow is a Swiggy-style food delivery app. Its support team reviews refund requests by hand: missing items, wrong items, late orders and poor quality. The head of support wants "an AI agent that handles refunds". The team has a day's requests to design with.

| request_id | city | order_value | reason | amount_requested | prior_refunds | tenure_months |
|:--|:--|:-:|:--|:-:|:-:|:-:|
| RF5001 | Indore | 410 | missing_item | 160 | 4 | 2 |

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting. Don't say it uses this process or data. The 120 requests in `data/feastnow_refunds.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

"An AI agent that handles refunds" is a wish, not a design. Nobody has said what the agent may do on its own, what it must hand to a person, how we know it worked, or what happens when it is wrong.

> <font color='purple'>**What does it take to turn "an agent that handles refunds" into something safe to switch on?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "An agent gets each step right 95% of the time. A task takes 10 steps. How often is the whole task right?" Options: "95%", "About 85%", "About 60%", "About 10%". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You know Python, pandas and LLM prompting. This masterclass adds the idea of an agent: an LLM that chooses actions in a loop.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | a dict of tools, a loop, a memory list | observe → decide → act → remember |
| 2 | `graphlib.TopologicalSorter`, done-checks | goal → tasks → order → done |
| 3 | powers of a probability, a call count | errors and costs compound |
| 4 | a routing rule, an audit log | humans approve the risky actions |

---

## <font color='blue'>How: From a Wish to a Safe Design</font>

```mermaid
flowchart LR
    A["Topic 1<br>Agent loop and frameworks"] --> B["Topic 2<br>Goal to task plan"]
    B --> C["Topic 3<br>Limits"]
    C --> D["Topic 4<br>Responsible use"]
    D --> E["Closing<br>A design to approve"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Build the Smallest Agent Loop, Then Map the Frameworks That Do It at Scale</font> `20 min`

> <font color='purple'>**What is an agent, underneath?**</font>

### <font color='green'>Example: the requests</font>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("feastnow_refunds.csv")
print(df.shape)
print(df.head(3).to_string(index=False))
```

**Output**

```
(120, 7)
request_id   city  order_value       reason  amount_requested  prior_refunds  tenure_months
    RF5001 Indore          410 missing_item               160              4              2
    RF5002   Pune         2290 missing_item               670              0             16
    RF5003   Pune         1820 missing_item               950              0             36
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** `to_string(index=False)` prints the rows without the 0, 1, 2 index.
- The first customer has asked for refunds 4 times before and joined 2 months ago. Should an agent approve this one on its own?

### <font color='green'>Extending it: an agent loop in nine lines</font>

**Predict before running: What will happen?**

```python
tools = {"lookup_order": lambda r: f"order value Rs {r['order_value']}",
         "check_history": lambda r: f"{r['prior_refunds']} earlier refunds",
         "draft_reply": lambda r: f"Refund Rs {r['amount_requested']} for {r['reason']}"}
plan = ["lookup_order", "check_history", "draft_reply"]   # an LLM would pick these
memory = []
req = df.iloc[0]
for step in plan:
    memory.append((step, tools[step](req)))
print(*memory, sep="\n")
```

**Output**

```
('lookup_order', 'order value Rs 410')
('check_history', '4 earlier refunds')
('draft_reply', 'Refund Rs 160 for missing_item')
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** **Tools** are functions the agent may call. Here they only read data; real ones might call an API or send a message.
- **Line 4** The **plan** is fixed here. In a real agent, an LLM reads the goal and the memory and picks the next tool each time round the loop.
- **Lines 5 to 8** **Memory** keeps what each step returned, so later steps can use it.
- Notice the problem: the agent drafted a refund even though it saw 4 earlier refunds. Nothing told it to stop. Topic 4 fixes that.

### <font color='green'>Extending it: the framework map</font>

Every agent framework wraps the same loop: tools, a planner (the LLM), memory, and a way to stop. They differ in how they organise it.

| Framework | Core idea | Fits when |
|:--|:--|:--|
| LangChain (with LangGraph) | Connects an LLM to tools, data and memory; LangGraph lays steps out as a graph with saved state, loops and pause points | one agent, or a fixed workflow, with many tools |
| CrewAI | A "crew" of agents, each with a role and a goal, working through assigned tasks in order or under a manager agent | work that splits into clear job roles |
| AutoGen (Microsoft) | Agents that talk to each other in a conversation; a person can join the chat | back-and-forth work, such as a writer and a critic |
| Plain Python | Your own loop, like the one above | learning, and small fixed tasks |

> <font color="red">**🎯 Instructor Note**</font> These projects change every few months, and Microsoft has been moving AutoGen into its newer Agent Framework. Point learners to each project's current docs rather than version numbers. The next sessions build with LangChain.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
memory = []
for step in ["a", "b", "a"]:
    memory.append(step)
print(len(memory), memory.count("a"))
```

**Options:**
- A) 2 1
- B) 3 1
- C) 3 2
- D) 2 2

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: memory keeps every step, repeats included.
- **B)** Wrong: "a" was added twice.
- **C)** Correct: three steps are remembered, two of them "a". A looping agent can repeat a step, and memory shows it.
- **D)** Wrong: there are three items, not two.

---

## <font color='blue'>Topic 2: Turn a Vague Automation Goal into a Task Plan with Order and Done-Checks</font> `22 min`

> <font color='purple'>**How would a project manager brief this agent?**</font>

A project manager doesn't say "handle refunds". They write a goal that can be checked, break it into tasks, put the tasks in order, and say when each one is done.

| Project-management step | For the refund agent |
|:--|:--|
| Goal you can measure | Reply to every refund request within 2 hours; a supervisor agrees with 95% of auto-decisions |
| Work breakdown | read requests, check history, apply policy, draft replies, flag for a human, daily report |
| Dependencies | can't apply policy before checking history |
| Done-check per task | a test that says yes or no |
| Owner | agent or person |

### <font color='green'>Example: tasks and their order</font>

**Predict before running: What will happen?**

```python
from graphlib import TopologicalSorter
tasks = {"read_requests": [], "check_history": ["read_requests"], "apply_policy": ["check_history"],
         "draft_replies": ["apply_policy"], "flag_for_human": ["apply_policy"],
         "daily_report": ["draft_replies", "flag_for_human"]}
order = list(TopologicalSorter(tasks).static_order())
print(order)
```

**Output**

```
['read_requests', 'check_history', 'apply_policy', 'draft_replies', 'flag_for_human', 'daily_report']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 4** Each task lists the tasks it waits for. This is the dependency list from a project plan.
- **Line 5** `TopologicalSorter` (built into Python) returns an order in which no task starts before what it needs.
- `draft_replies` and `flag_for_human` both wait only for `apply_policy`, so they could run side by side. That is where a second agent helps.

### <font color='green'>Extending it: done-checks</font>

```python
done_when = {"read_requests": len(df) == 120, "check_history": df["prior_refunds"].notna().all(),
             "apply_policy": True, "draft_replies": False, "flag_for_human": False, "daily_report": False}
pending = [t for t in order if not done_when[t]]
print("done:", len(order) - len(pending), "of", len(order), "| next:", pending[0])
```

**Output**

```
done: 3 of 6 | next: draft_replies
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Each task has a yes/no check. The first two are real tests on the data; the rest are set by hand for this demo.
- **Line 3** The agent always knows what is left and what comes next.
- Without done-checks, an agent can loop forever or stop too early. "Done" must be something a program can test.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
print(list(TopologicalSorter({"c": ["b"], "b": ["a"], "a": []}).static_order()))
```

**Options:**
- A) ['a', 'b', 'c']
- B) ['c', 'b', 'a']
- C) ['b', 'a', 'c']
- D) ['a', 'c', 'b']

**Correct Answer:** A

**Explanation:**
- **A)** Correct: "a" needs nothing, "b" needs "a", and "c" needs "b".
- **B)** Wrong: that puts each task before the one it needs.
- **C)** Wrong: "b" cannot start before "a".
- **D)** Wrong: "c" cannot start before "b".

---

## <font color='blue'>Topic 3: Measure Why Long, Many-Agent Tasks Fail and What They Cost</font> `20 min`

> <font color='purple'>**If each step is usually right, why do agents still fail?**</font>

### <font color='green'>Example: errors compound</font>

```python
for p in [0.99, 0.95, 0.90]:
    print(p, [round(p ** n, 2) for n in (1, 5, 10, 20)])
```

**Output**

```
0.99 [0.99, 0.95, 0.9, 0.82]
0.95 [0.95, 0.77, 0.6, 0.36]
0.9 [0.9, 0.59, 0.35, 0.12]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** If steps fail independently, the whole task is right only when every step is right: `p` multiplied by itself once per step.
- At 95% per step, a 10-step task is fully right only 60% of the time.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "About 60%".

### <font color='green'>Extending it: the chart</font>

```python
steps = range(1, 21)
plt.figure(figsize=(9, 3.6))
for p, c in [(0.99, "#16a34a"), (0.95, "#d97706"), (0.90, "#dc2626")]:
    plt.plot(steps, [p ** n * 100 for n in steps], color=c, label=f"{p:.0%} per step")
plt.xticks([1, 5, 10, 15, 20]); plt.ylim(0, 105); plt.xlabel("Steps in the task"); plt.ylabel("Whole task right (%)")
plt.title("Small error rates per step add up over a long task"); plt.legend(); plt.show()
```

**Output**

<p align="center"><img src="images/agent_01_compound.png" alt="Line chart of whole-task success against number of steps from 1 to 20: at 99 percent per step it falls to about 82 percent, at 95 percent to about 36 percent, at 90 percent to about 12 percent" width="900"></p>

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `f"{p:.0%}"` formats 0.95 as "95%".
- The lesson for design: keep tasks short, check results between steps, and let a person review before anything that can't be undone.

### <font color='green'>Extending it: the cost of many agents</font>

```python
agents, rounds, calls_each = 3, 4, 2
print("LLM calls for one request:", agents * rounds * calls_each, "| for 120 requests:", agents * rounds * calls_each * 120)
```

**Output**

```
LLM calls for one request: 24 | for 120 requests: 2880
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Three agents (say, investigator, decider, reviewer) that discuss for 4 rounds, each making 2 LLM calls a round.
- A day's refunds become 2,880 calls. Each call costs money and seconds. A fixed rule does the same check in microseconds for free.

Where multi-agent automation is heading, and where it stands now:

| Heading towards | Current limit |
|:--|:--|
| Agents that plan and run long tasks end to end | errors compound over steps; long runs drift from the goal |
| Teams of specialist agents | more agents means more calls, cost and delay, and harder debugging |
| Agents using real software: browsers, email, payments | every tool is a new way to cause real damage |
| Agents that learn from past runs | memory can store mistakes and private data |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
print(round(0.9 ** 3, 3), round(1 - 0.9 ** 3, 3))
```

**Options:**
- A) 0.7 0.3
- B) 0.9 0.1
- C) 0.27 0.73
- D) 0.729 0.271

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the values are rounded to 3 places, not 1.
- **B)** Wrong: that is one step, not three.
- **C)** Wrong: 0.27 is the 3-step failure rate, written as the success rate.
- **D)** Correct: three 90% steps all succeed 72.9% of the time, so 27.1% of runs have at least one error.

---

## <font color='blue'>Topic 4: Put a Human Gate and an Audit Log on an Agent That Moves Money</font> `18 min`

> <font color='purple'>**Which decisions should the agent never make alone?**</font>

### <font color='green'>Example: a routing rule</font>

**Predict before running: What will happen?**

```python
def route(r):
    if r["amount_requested"] > 1000 or r["prior_refunds"] >= 3:
        return "human"
    return "auto"
df["route"] = df.apply(route, axis=1)
print(df["route"].value_counts().to_dict())
print("money in auto decisions: Rs", df.loc[df["route"] == "auto", "amount_requested"].sum(), "of", df["amount_requested"].sum())
```

**Output**

```
{'auto': 94, 'human': 26}
money in auto decisions: Rs 43530 of 65570
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** The gate is plain code, not a prompt. An LLM can be talked out of an instruction; an `if` statement cannot.
- **Line 5** `apply(..., axis=1)` runs the rule on each row.
- The agent handles 94 of 120 requests alone; 26 go to a person, covering Rs 22,040 of the Rs 65,570 requested.

### <font color='green'>Extending it: why each one was flagged</font>

```python
h = df[df["route"] == "human"]
print("over Rs 1,000:", (h["amount_requested"] > 1000).sum(), "| 3+ earlier refunds:", (h["prior_refunds"] >= 3).sum(), "| both:", ((h["amount_requested"] > 1000) & (h["prior_refunds"] >= 3)).sum())
```

**Output**

```
over Rs 1,000: 12 | 3+ earlier refunds: 17 | both: 3
```

#### <font color='#c2410c'>Code Explanation</font>

- 12 + 17 − 3 = 26: three requests broke both rules. A reviewer should see which rule fired, so the reason must be recorded.

### <font color='green'>Extending it: an audit log</font>

```python
log = [{"id": r.request_id, "route": r.route, "rule": "amount" if r.amount_requested > 1000 else ("history" if r.prior_refunds >= 3 else "none")} for r in df.head(4).itertuples()]
print(pd.DataFrame(log).to_string(index=False))
```

**Output**

```
    id route    rule
RF5001 human history
RF5002  auto    none
RF5003  auto    none
RF5004  auto    none
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `itertuples()` gives each row with named fields. Every decision gets a record: what, which rule, and (in a real system) when and by whom.
- RF5001, the customer from Topic 1, now goes to a person.

Responsible-use checklist for any autonomous system:

| Question | For the refund agent |
|:--|:--|
| What can it do without asking? | only refunds up to Rs 1,000 for customers with fewer than 3 earlier refunds |
| Who approves the rest? | a support supervisor, within the 2-hour goal |
| Can every action be traced? | yes: the audit log records the request, route and rule |
| What data leaves the company? | customer names and phone numbers are removed before any LLM call |
| Who is accountable for a wrong refund? | the support head, not "the AI" |
| How is it switched off? | one setting sends every request to a person |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
r = {"amount_requested": 900, "prior_refunds": 3}
print(route(r), route({"amount_requested": 1000, "prior_refunds": 2}))
```

**Options:**
- A) auto auto
- B) human auto
- C) human human
- D) auto human

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 3 earlier refunds meets the `>= 3` rule.
- **B)** Correct: the first is flagged for history; the second is exactly Rs 1,000, which is not more than 1,000.
- **C)** Wrong: `> 1000` does not include 1,000 itself.
- **D)** Wrong: the results are the other way round.

> <font color="red">**🎯 Instructor Note**</font> Edge values like exactly Rs 1,000 are where policies and code disagree. Ask: "Did the policy say 'over' or 'Rs 1,000 and above'?"

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**What would we now hand the head of support to approve?**</font>

### <font color='green'>Outcome</font>

| | The wish | The design |
|:--|:--|:--|
| Goal | "an agent that handles refunds" | reply within 2 hours; 95% supervisor agreement |
| Plan | none | 6 tasks in a checked order, each with a done-test |
| Limits | unknown | short steps, checks between them, cost counted |
| Control | the agent decides everything | 94 auto, 26 to a person, by a coded rule |
| Trace | none | an audit log of every decision |

> <font color='green'>**Therefore,**</font> an agent is a loop of tools, a planner, memory and a stop condition, and frameworks such as LangChain, CrewAI and AutoGen package that loop in different ways. The hard part isn't the loop. It's the project-management work around it: a measurable goal, ordered tasks with done-checks, awareness that errors and costs compound, and human gates for decisions that move money.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| The framework ecosystem | LangChain/LangGraph for tools and workflows, CrewAI for role-based teams, AutoGen for agents in conversation: all wrap the same loop. |
| Goal-oriented design | A measurable goal, a task breakdown, dependencies, done-checks and owners, as in any project plan. |
| Where multi-agent automation is heading, and its limits | Longer and more autonomous tasks, but errors compound (95% per step gives 60% over 10 steps) and calls multiply. |
| Responsible use | Coded gates, human approval for risky actions, audit logs, private data kept out, a named owner and an off switch. |
| **Practical value** | You can turn "build us an agent" into a design a manager can check and approve. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
