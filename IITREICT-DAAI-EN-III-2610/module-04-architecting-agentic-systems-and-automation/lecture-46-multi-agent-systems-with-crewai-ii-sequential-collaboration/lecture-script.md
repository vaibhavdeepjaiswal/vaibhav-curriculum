# <font color='#1d4ed8'>Lecture Script: Multi-Agent Systems with CrewAI II: Sequential Collaboration</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Plan an analyse → check → write pipeline for ride data | Orchestrate agents to manage sequential tasks | 22 |
| 2 | Wire the tasks so each one receives earlier work | Pass work between agents in a crew | 28 |
| 3 | Run the crew and read every hand-off | Observe how a crew collaborates toward a goal | 32 |
| 4 | Check the numbers in code and rebuild the weak step | Build a multi-agent workflow for an analytical task | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> This continues Lecture 45. Agents run on local Qwen2.5-1.5B-Instruct through `data/local_qwen_crew.py`, so no API key is needed. Every output below is real. A crew run takes a few minutes on a CPU.

---

## <font color='blue'>Scenario</font>

ZoomRide is a Rapido-style bike-taxi service in Bengaluru. The city manager wants a weekly note: which zone loses the most rides to cancellation, and when.

| ride_id | zone | hour | wait_min | cancelled | fare |
|:--|:--|:-:|:-:|:-:|:-:|
| R3001 | Koramangala | 15 | 9 | 1 | 0 |

`zoomride_rides.csv` holds 120 ride requests across five zones. `cancelled` is 1 when the ride didn't happen.

> <font color="red">**🎯 Instructor Note**</font> Rapido is only the setting. Don't say it uses this process or data. The 120 rides are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

In a newsroom, a reporter writes, a fact checker checks, and an editor polishes, in that order. Each person works on what the previous one handed over. A crew of agents can work the same way.

> <font color='purple'>**When agents work in sequence, does each hand-off make the result better or carry mistakes forward?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Our crew has a fact checker between the analyst and the writer. Will the final note contain only correct numbers: yes or no?" Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You built a crew with roles and tasks. Today we control what each task receives.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | pandas, the facts string | the analytical work and the pipeline plan |
| 2 | `Task(context=[...])`, `Process.sequential` | who receives whose work |
| 3 | `kickoff()`, the call log | read every hand-off |
| 4 | a number check in code, a code-built finding | catch bad numbers and fix the weak step |

---

## <font color='blue'>How: From Plan to Checked Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>Plan the sequence"] --> B["Topic 2<br>Wire the hand-offs"]
    B --> C["Topic 3<br>Watch them work"]
    C --> D["Topic 4<br>Check and rebuild"]
    D --> E["Closing<br>Send the note?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Plan an Analyse → Check → Write Pipeline for Ride Data</font> `22 min`

> <font color='purple'>**What must happen first, second and third?**</font>

### <font color='green'>Example: the rides</font>

```python
import os, re
os.environ["CREWAI_TRACING_ENABLED"] = "false"; os.environ["OTEL_SDK_DISABLED"] = "true"
import pandas as pd
rides = pd.read_csv("zoomride_rides.csv")
rides["peak"] = rides["hour"].isin([8, 9, 18, 19])
print(rides.shape)
print(rides.head(3).to_string(index=False))
```

**Output**

```
(120, 7)
ride_id        zone  hour  wait_min  cancelled  fare  peak
  R3001 Koramangala    15         9          1     0 False
  R3002  Whitefield    15        10          0   109 False
  R3003 Indiranagar    10         6          0   109 False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Peak hours are the office rush: 8 to 10 am and 6 to 8 pm.
- A cancelled ride has fare 0, as in R3001.

### <font color='green'>Extending it: the facts per zone</font>

```python
z = rides.groupby("zone").agg(rides=("ride_id", "size"), cancel_pct=("cancelled", "mean"), median_wait=("wait_min", "median"))
z["cancel_pct"] = (z["cancel_pct"] * 100).round(1)
pk = rides[rides["peak"]].groupby("zone")["cancelled"].mean().mul(100).round(1)
facts = "; ".join(f"{n}: {r.cancel_pct}% cancelled, {r.median_wait} min median wait, {pk[n]}% cancelled at peak hours" for n, r in z.iterrows())
print(facts)
```

**Output**

```
Electronic City: 8.3% cancelled, 6.0 min median wait, 7.7% cancelled at peak hours; Hebbal: 4.2% cancelled, 5.5 min median wait, 6.7% cancelled at peak hours; Indiranagar: 4.2% cancelled, 6.0 min median wait, 0.0% cancelled at peak hours; Koramangala: 4.2% cancelled, 6.0 min median wait, 0.0% cancelled at peak hours; Whitefield: 25.0% cancelled, 9.5 min median wait, 45.5% cancelled at peak hours
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Per zone: number of rides, share cancelled, median wait.
- **Line 3** The share cancelled during peak hours only.
- Whitefield stands out: 25% cancelled overall, 45.5% at peak, and the longest wait.

| Order | Task | Agent | Needs |
|:-:|:--|:--|:--|
| 1 | find the worst zone and its numbers | Ride data analyst | the facts |
| 2 | check every number | Fact checker | the facts + the analyst's finding |
| 3 | write a 3-sentence note | Report writer | the finding + the check |

In a **sequential process**, tasks run one after another, and each can use what earlier tasks produced.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
t1, t2 = "find", "check"
context = {t2: [t1], "write": [t1, t2]}
print(len(context["write"]), context["check"][0])
```

**Options:**
- A) 1 check
- B) 2 check
- C) 2 find
- D) 3 find

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: "write" receives two earlier tasks.
- **B)** Wrong: the check task receives "find", not itself.
- **C)** Correct: the writer gets 2 inputs; the checker's first input is "find".
- **D)** Wrong: there are only two items in the writer's list.

---

## <font color='blue'>Topic 2: Wire the Tasks So Each One Receives Earlier Work</font> `28 min`

> <font color='purple'>**How does the checker get the analyst's finding?**</font>

### <font color='green'>Example: three agents</font>

```python
from crewai import Agent, Task, Crew, Process
from local_qwen_crew import LocalQwenCrew, CALLS
llm = LocalQwenCrew(model="local-qwen2.5-1.5b")
analyst = Agent(role="Ride data analyst", goal="Find the zone with the worst cancellations and when they happen",
                backstory="You quote exact figures from the facts and never estimate.", llm=llm)
checker = Agent(role="Fact checker", goal="Confirm every number in the analyst's finding matches the facts",
                backstory="You compare each number with the facts and list any that differ.", llm=llm)
writer = Agent(role="Report writer", goal="Write a 3-sentence note for the Bengaluru city manager",
               backstory="You use only checked numbers and end with one recommended action.", llm=llm)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `Process` lets us choose how tasks run. We will use `Process.sequential`.
- Each backstory names the habit we want: exact figures, compare each number, use only checked numbers.

### <font color='green'>Extending it: tasks with `context`</font>

```python
find = Task(description="Facts: " + facts + "\nWhich zone has the highest cancellation %? Give its overall %, peak-hour % and median wait.",
            expected_output="Zone name with its three numbers", agent=analyst)
check = Task(description="Facts: " + facts + "\nCheck each number in the analyst's finding against the facts. Say CORRECT or list the wrong numbers.",
             expected_output="CORRECT, or the wrong numbers with the right values", agent=checker, context=[find])
write = Task(description="Write a 3-sentence note for the city manager using the checked finding. End with one action.",
             expected_output="A 3-sentence note", agent=writer, context=[find, check])
print([(t.agent.role, len(t.context) if isinstance(t.context, list) else 0) for t in [find, check, write]])
```

**Output**

```
[('Ride data analyst', 0), ('Fact checker', 1), ('Report writer', 2)]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `context=[find]`: the checker receives the analyst's output, plus the facts in its own description.
- **Line 6** `context=[find, check]`: the writer receives both earlier outputs, but **not** the facts. It must trust them.
- **Line 7** The output shows how many earlier tasks each one receives: 0, 1, 2.

| Task | Sees the facts? | Sees earlier work |
|:--|:-:|:--|
| find | yes | nothing |
| check | yes | the finding |
| write | no | the finding and the check |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
order = ["find", "check", "write"]
ctx = {"check": ["find"], "write": ["find", "check"]}
print([t for t in order if t not in ctx], sum(len(v) for v in ctx.values()))
```

**Options:**
- A) ['find'] 3
- B) [] 3
- C) ['find'] 2
- D) ['write'] 3

**Correct Answer:** A

**Explanation:**
- **A)** Correct: only "find" has no context entry, and there are 1 + 2 = 3 hand-offs.
- **B)** Wrong: "find" is not a key in `ctx`.
- **C)** Wrong: the sum counts all three hand-offs.
- **D)** Wrong: "write" is a key in `ctx`.

---

## <font color='blue'>Topic 3: Run the Crew and Read Every Hand-Off</font> `32 min`

> <font color='purple'>**What does each agent pass on, and does the next one notice mistakes?**</font>

### <font color='green'>Example: kick off</font>

**Predict before running: What will happen?**

```python
crew = Crew(agents=[analyst, checker, writer], tasks=[find, check, write], process=Process.sequential)
result = crew.kickoff()
for t in result.tasks_output:
    print(f"[{t.agent}]\n{t.raw}\n")
```

**Output**

```
[Ride data analyst]
Electronic City: 8.3%, 6.0 minutes, 14.3%
Hebbal: 4.2%, 5.5 minutes, 10.0%
Indiranagar: 4.2%, 6.0 minutes, 5.5 minutes
Koramangala: 4.2%, 6.0 minutes, 5.5 minutes
Whitefield: 25.0%, 9.5 minutes, 45.5%

[Fact checker]
CORRECT: The numbers match the facts.

[Report writer]
The electronic city has an 8.3% increase in traffic congestion compared to last year, taking 6.0 minutes longer to travel through the area. Hebbal also saw a significant rise of 4.2%. Indiranagar and Koramangala maintained their average speeds at 5.5 minutes each, while Whitefield experienced a notable improvement with a 25.0% decrease in congestion time. These findings highlight the need for comprehensive urban planning strategies to manage traffic effectively.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Analyst:** listed every zone instead of naming the worst one. The peak-hour numbers are wrong: 14.3% (really 7.7%), 10.0% (really 6.7%), and "5.5 minutes" where a percentage belongs (really 0.0%).
- **Checker:** said CORRECT. It missed all four errors.
- **Writer:** turned ride cancellations into "traffic congestion compared to last year" and called Whitefield's 25% an "improvement". The data says nothing about traffic or last year.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no. Each hand-off carried the mistakes forward, and the writer added new ones.

### <font color='green'>Extending it: what the writer actually received</font>

```python
w_prompt = CALLS[-1]["messages"][-1]["content"]
i = w_prompt.find("context")
print(len(w_prompt), "characters sent to the writer")
print(w_prompt[i - 20:i + 330] if i >= 0 else w_prompt[-350:])
```

**Output**

```
586 characters sent to the writer
mmary.

This is the context you're working with:
Electronic City: 8.3%, 6.0 minutes, 14.3%
Hebbal: 4.2%, 5.5 minutes, 10.0%
Indiranagar: 4.2%, 6.0 minutes, 5.5 minutes
Koramangala: 4.2%, 6.0 minutes, 5.5 minutes
Whitefield: 25.0%, 9.5 minutes, 45.5%

----------

CORRECT: The numbers match the facts.

Provide your complete response:
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Print from 20 characters before the word "context", which is why the output starts mid-word.
- This is how `context` works: CrewAI pastes earlier outputs into the next prompt, separated by `----------`.
- The writer saw bare numbers with no labels, no mention of "cancelled", and a "CORRECT" stamp. It guessed what the numbers meant, and guessed wrong.

### <font color='green'>Extending it: the call log</font>

```python
for c in CALLS:
    print(f"{c['agent']:<18} {c['prompt_chars']:>5} chars in {len(c['reply']):>4} chars out")
```

**Output**

```
Ride data analyst    884 chars in  200 chars out
Fact checker        1156 chars in   37 chars out
Report writer        752 chars in  466 chars out
```

#### <font color='#c2410c'>Code Explanation</font>

- The checker read 1,156 characters and replied with 37: one line, no number-by-number comparison.
- A hand-off is only as good as what is written in it. Bare numbers lose their meaning.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
calls = [{"agent": "analyst", "chars": 900}, {"agent": "checker", "chars": 1300}, {"agent": "writer", "chars": 1700}]
print(max(calls, key=lambda c: c["chars"])["agent"], calls[1]["chars"] - calls[0]["chars"])
```

**Options:**
- A) checker 400
- B) writer 800
- C) writer 1700
- D) writer 400

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the writer has the most characters.
- **B)** Wrong: 1300 − 900 is 400.
- **C)** Wrong: the second value is a difference, not a count.
- **D)** Correct: the writer has the largest count, and 1300 − 900 = 400.

---

## <font color='blue'>Topic 4: Check the Numbers in Code and Rebuild the Weak Step</font> `26 min`

> <font color='purple'>**How do we build a crew whose report we can trust?**</font>

### <font color='green'>Example: a code check on every hand-off</font>

```python
allowed = set(re.findall(r"\d+(?:\.\d+)?", facts))
for t in result.tasks_output:
    found = re.findall(r"\d+(?:\.\d+)?", t.raw)
    print(t.agent, "| numbers:", found, "| not in facts:", [n for n in found if n not in allowed])
```

**Output**

```
Ride data analyst | numbers: ['8.3', '6.0', '14.3', '4.2', '5.5', '10.0', '4.2', '6.0', '5.5', '4.2', '6.0', '5.5', '25.0', '9.5', '45.5'] | not in facts: ['14.3', '10.0']
Fact checker | numbers: [] | not in facts: []
Report writer | numbers: ['8.3', '6.0', '4.2', '5.5', '25.0'] | not in facts: []
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Every number that appears in the facts.
- The code check caught the two invented numbers that the checker agent missed.
- But it passed the writer: every number is real, only their meaning is wrong. A number check can't see "congestion" or "improvement".

### <font color='green'>Extending it: compute the finding in code, keep the writer</font>

**Predict before running: What will happen?**

```python
worst = z["cancel_pct"].idxmax()
finding = (f"{worst}: {z.loc[worst, 'cancel_pct']}% of bike-taxi rides cancelled, {pk[worst]}% at peak hours, "
           f"median wait {z.loc[worst, 'median_wait']} min; other zones {z['cancel_pct'].drop(worst).min()}% to {z['cancel_pct'].drop(worst).max()}% cancelled.")
write2 = Task(description="Checked finding about ride cancellations: " + finding + "\nWrite a 3-sentence note for the city manager about these ride cancellations. End with one action.",
              expected_output="A 3-sentence note", agent=writer)
r2 = Crew(agents=[writer], tasks=[write2]).kickoff()
print(finding)
print(r2.raw)
```

**Output**

```
Whitefield: 25.0% of bike-taxi rides cancelled, 45.5% at peak hours, median wait 9.5 min; other zones 4.2% to 8.3% cancelled.
The recent data on ride cancellations in Bengaluru highlights significant issues across various zones. In Whitefield, 25% of bike-taxi rides were canceled, particularly during peak hours when the median wait time was 9.5 minutes. This trend suggests inefficiencies in service management that need immediate attention. I recommend reviewing the current operational protocols and considering strategies to reduce cancellation rates and improve customer satisfaction.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** Code does the analysis and the checking: worst zone, its numbers, and the range for the rest. The finding is a full sentence with labels, so the meaning survives the hand-off.
- **Line 6** Only the writer agent remains. Its job is language.
- The note is now about cancellations and names Whitefield. It still blurs one fact: 9.5 minutes is the median wait for all of Whitefield's rides, not just peak hours.

### <font color='green'>Extending it: check the new note in code</font>

```python
nums = re.findall(r"\d+(?:\.\d+)?", r2.raw)
low = r2.raw.lower()
print("not in facts:", [n for n in nums if n not in allowed], "| mentions cancel:", "cancel" in low, "| mentions congestion:", "congestion" in low)
```

**Output**

```
not in facts: ['25'] | mentions cancel: True | mentions congestion: False
```

#### <font color='#c2410c'>Code Explanation</font>

- "25" is flagged because the facts say "25.0". This is a **false alarm**: the check compares text, not values. Comparing as numbers (`float`) would fix it.
- The topic word is right and the wrong topic is gone.

| Version | Wrong numbers | Wrong meaning | Checks that caught it |
|:--|:-:|:-:|:--|
| Analyst → checker → writer | 2 invented, 2 misplaced | congestion, improvement | code: 2 of 4; checker agent: 0 |
| Code finding → writer | 0 | wait time blurred into peak hours | code: 1 false alarm |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
facts_q = "Whitefield: 25.0% cancelled"
print([n for n in ["25.0", "45", "25"] if n not in re.findall(r"\d+(?:\.\d+)?", facts_q)])
```

**Options:**
- A) ['45']
- B) ['45', '25']
- C) []
- D) ['25.0', '45', '25']

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: "25" isn't in the list found, which holds only "25.0".
- **B)** Correct: "45" is invented, and "25" is a false alarm from comparing text.
- **C)** Wrong: two of the three are not found.
- **D)** Wrong: "25.0" is found in the facts.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Would you send the final note to the city manager?**</font>

### <font color='green'>Outcome</font>

| Question | Answer |
|:--|:--|
| Did the checker agent catch errors? | No: it approved four wrong numbers |
| Did hand-offs keep meaning? | No: bare numbers became "traffic congestion" |
| What fixed it? | Code did the analysis and checks; a labelled finding went to the writer |
| Send it? | After a person fixes the one blurred sentence: yes |

> <font color='green'>**Therefore,**</font> a sequential crew passes each output into the next prompt, so a mistake early in the chain reaches the end, and an agent checker from the same model doesn't stop it. Reading every hand-off showed where meaning was lost. The workflow became trustworthy when code did the analysis and the number check, hand-offs carried full labelled sentences, and the agent did only the writing.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Orchestrating sequential tasks | Order tasks so each needs only what came before; `Process.sequential` runs them in order. |
| Passing work between agents | `context=[...]` pastes earlier outputs into the next prompt. Pass labelled sentences, not bare numbers. |
| Observing collaboration | Print every `tasks_output` and the prompt each agent received; an "approved" stamp proves nothing. |
| Building an analytical workflow | Analysis and number checks in code, language in the agent, and a person before sending. |
| **Practical value** | You can design a crew whose hand-offs you can inspect and whose numbers you can trust. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
