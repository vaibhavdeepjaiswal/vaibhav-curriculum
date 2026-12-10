# <font color='#1d4ed8'>Lecture Script: Multi-Agent Systems with CrewAI I: Roles and Tasks</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Give one agent the whole job, and see why teams split work | Explain what a multi-agent system is | 24 |
| 2 | Write three agents and three tasks in CrewAI | Define agent roles and tasks with CrewAI | 28 |
| 3 | Run the crew and look inside each role's work | Assign diverse roles to specialised agents | 32 |
| 4 | Judge the crew's answer and fix the step that went wrong | Set up a simple crew for a goal | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Install with `pip install crewai` (Python 3.10 to 3.13). Every agent here runs on local Qwen2.5-1.5B-Instruct through a small wrapper in `data/local_qwen_crew.py`, so no API key is needed. Every output below is real. A crew run takes a few minutes on a CPU.

---

## <font color='blue'>Scenario</font>

ExamPath is a PhysicsWallah-style test-prep app. The growth team wants one thing each week: find the course whose students are drifting away, and send them a short message to bring them back.

| course | enrolled | active_last_week | avg_minutes | mock_test_takers |
|:--|:-:|:-:|:-:|:-:|
| JEE Physics | 4200 | 2730 | 46 | 1510 |

`exampath_weekly.csv` holds six courses for one week.

> <font color="red">**🎯 Instructor Note**</font> PhysicsWallah is only the setting. Don't say it uses this process or data. The six courses and their numbers are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The job has three parts: read the numbers, write a message for 17-year-olds, and check the message before it goes out. A newsroom gives these to three people. Can we give them to three agents?

> <font color='purple'>**Does splitting a job into specialised agents make the answer more reliable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Three agents check each other's work. Will the final message name the right course: yes, no, or depends?" Give learners 30 seconds to respond in chat. Reveal the answer in Topic 3.

---

## <font color='blue'>What We Will Use</font>

You have built one agent with tools. Today several agents work together.

| Topic | Tools | Idea |
|:-:|:--|:--|
| 1 | `Agent`, `Task`, `Crew` with one agent | the baseline: one helper does everything |
| 2 | `role`, `goal`, `backstory`, `expected_output` | each agent has a job title and a job |
| 3 | `crew.kickoff()`, a call log | see what each role was told and said |
| 4 | facts computed in code, a code check | put exact work where it can't go wrong |

---

## <font color='blue'>How: From One Helper to a Crew of Specialists</font>

```mermaid
flowchart LR
    A["Topic 1<br>One agent"] --> B["Topic 2<br>Define roles and tasks"]
    B --> C["Topic 3<br>Run and inspect"]
    C --> D["Topic 4<br>Judge and fix"]
    D --> E["Closing<br>When is a crew worth it?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Give One Agent the Whole Job, and See Why Teams Split Work</font> `24 min`

> <font color='purple'>**What does one general helper do with a three-part job?**</font>

### <font color='green'>Example: the week's numbers</font>

```python
import os
os.environ["CREWAI_TRACING_ENABLED"] = "false"; os.environ["OTEL_SDK_DISABLED"] = "true"
import pandas as pd
wk = pd.read_csv("exampath_weekly.csv")
wk["active_pct"] = (wk["active_last_week"] / wk["enrolled"] * 100).round(1)
print(wk.to_string(index=False))
```

**Output**

```
        course  enrolled  active_last_week  avg_minutes  mock_test_takers  active_pct
   JEE Physics      4200              2730           46              1510        65.0
 JEE Chemistry      3900              2496           41              1302        64.0
     JEE Maths      4100              2788           52              1655        68.0
  NEET Biology      5200              3640           58              2240        70.0
NEET Chemistry      3600              1116           23               410        31.0
  CUET English      2800              1792           31               890        64.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Turns off CrewAI's usage tracing, so nothing leaves the laptop.
- **Line 5** Active % = students active last week ÷ enrolled. NEET Chemistry, at 31%, is far below every other course.

### <font color='green'>Extending it: the facts as one line of text</font>

```python
low = wk.sort_values("active_pct").iloc[0]
facts = "; ".join(f"{r.course}: {r.active_pct}% active, {r.avg_minutes} min average" for r in wk.itertuples())
print("lowest:", low["course"], low["active_pct"])
print(facts)
```

**Output**

```
lowest: NEET Chemistry 31.0
JEE Physics: 65.0% active, 46 min average; JEE Chemistry: 64.0% active, 41 min average; JEE Maths: 68.0% active, 52 min average; NEET Biology: 70.0% active, 58 min average; NEET Chemistry: 31.0% active, 23 min average; CUET English: 64.0% active, 31 min average
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Code finds the right answer in one line. We keep `low` to check the agents later.
- **Line 2** `facts` is the text every agent will receive.

### <font color='green'>Extending it: one agent does everything</font>

**Predict before running: What will happen?**

```python
from crewai import Agent, Task, Crew
from local_qwen_crew import LocalQwenCrew, CALLS
llm = LocalQwenCrew(model="local-qwen2.5-1.5b")
helper = Agent(role="Assistant", goal="Help the growth team", backstory="You help with anything.", llm=llm)
job = Task(description="Find the course with the lowest active % and write a 2-sentence app message to bring its students back. Facts: " + facts,
           expected_output="The course name, then the message", agent=helper)
solo = Crew(agents=[helper], tasks=[job]).kickoff()
print(solo.raw)
```

**Output**

```
Course Name: NEET Chemistry  
App Message: "We understand that you're feeling lost in the chemistry maze. We've noticed that our class has only 31% of students actively engaged. Let's work together to make this subject more accessible and enjoyable. Join us today and let's get those grades up!"
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `LocalQwenCrew` is our wrapper that lets CrewAI use the local model. With an API key you would write `LLM(model="anthropic/claude-sonnet-5-5")` instead.
- **Line 4** An **agent** has a `role`, a `goal` and a `backstory`. Here they are vague on purpose.
- **Line 5** A **task** says what to do and what the result should look like.
- **Line 7** A **crew** runs tasks with agents. One agent and one task is the smallest crew.
- The course is right. But the message is 4 sentences, not 2, and it tells students "only 31% of students" are engaged: not something you'd send to them. Nobody checked.

| One helper | A team |
|:--|:--|
| one prompt holds every instruction | each member gets one clear job |
| no second look | a reviewer checks before sending |
| hard to tell which part went wrong | each member's output can be read |

A **multi-agent system** is a set of agents, each with its own role and task, whose outputs feed each other toward one goal.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
roles = {"analyst": "find", "writer": "write", "reviewer": "check"}
print(len(roles), sorted(roles)[0], roles["writer"])
```

**Options:**
- A) 3 reviewer write
- B) 3 analyst find
- C) 3 analyst write
- D) 6 analyst write

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: sorted keys start with "analyst".
- **B)** Wrong: `roles["writer"]` is "write".
- **C)** Correct: 3 keys; "analyst" comes first alphabetically; the writer's job is "write".
- **D)** Wrong: `len` of a dict counts keys, not keys and values.

---

## <font color='blue'>Topic 2: Write Three Agents and Three Tasks in CrewAI</font> `28 min`

> <font color='purple'>**How do we tell each agent what it is and what it must hand over?**</font>

### <font color='green'>Example: three specialised agents</font>

```python
analyst = Agent(role="Learning data analyst", goal="Find which course most needs attention, using only the numbers given",
                backstory="You compare percentages carefully and always quote the exact figures.", llm=llm)
writer = Agent(role="Student messaging writer", goal="Write short, warm app messages that bring students back",
               backstory="You write for 17-year-olds preparing for exams. You never invent offers or numbers.", llm=llm)
reviewer = Agent(role="Message reviewer", goal="Make sure the message is accurate and promises nothing extra",
                 backstory="You check every message against the analyst's finding before it is sent.", llm=llm)
print([a.role for a in [analyst, writer, reviewer]])
```

**Output**

```
['Learning data analyst', 'Student messaging writer', 'Message reviewer']
```

#### <font color='#c2410c'>Code Explanation</font>

| Field | Answers | Analyst example |
|:--|:--|:--|
| `role` | Who am I? | Learning data analyst |
| `goal` | What am I trying to achieve? | find the course that most needs attention |
| `backstory` | How do I work? | compare carefully, quote exact figures |

- The three agents share one model. Only their instructions differ. A "specialist" here means a specialised prompt, not a different brain.

### <font color='green'>Extending it: one task per agent</font>

```python
find = Task(description="Facts: " + facts + "\nName the course with the lowest active % and give its % and average minutes.",
            expected_output="One sentence: course, active %, average minutes", agent=analyst)
write = Task(description="Write a 2-sentence app message for students of the course the analyst named.",
             expected_output="A 2-sentence message", agent=writer)
review = Task(description="Check the message. Reply APPROVED and the message if it is accurate, or FIX and the problem.",
              expected_output="APPROVED or FIX, then the message or the problem", agent=reviewer)
print([t.agent.role for t in [find, write, review]])
```

**Output**

```
['Learning data analyst', 'Student messaging writer', 'Message reviewer']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Only the analyst's task contains the facts.
- **Line 3** The writer's task says "the course the analyst named". In a crew, each task's result is passed to the next task.
- **Line 6** `expected_output` is the hand-over format. "APPROVED or FIX" makes the reviewer's answer easy to read in code.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
tasks = [("find", "analyst"), ("write", "writer"), ("review", "reviewer")]
print(tasks[1][1], [t for t, a in tasks].index("review"))
```

**Options:**
- A) writer 2
- B) write 2
- C) writer 3
- D) analyst 1

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the second pair's agent is "writer", and "review" is at index 2.
- **B)** Wrong: `[1][1]` is the agent, not the task name.
- **C)** Wrong: list indexes start at 0.
- **D)** Wrong: `tasks[1]` is the second pair.

---

## <font color='blue'>Topic 3: Run the Crew and Look Inside Each Role's Work</font> `32 min`

> <font color='purple'>**Does each specialist do its own job well?**</font>

### <font color='green'>Example: kick off the crew</font>

**Predict before running: What will happen?**

```python
import re
EMOJI = "[\U00010000-\U0010FFFF\u2600-\u27BF]"
CALLS.clear()
crew = Crew(agents=[analyst, writer, reviewer], tasks=[find, write, review])
result = crew.kickoff()
for t in result.tasks_output:
    print(f"[{t.agent}]\n{re.sub(EMOJI, '', t.raw).strip()}\n")
```

**Output**

```
[Learning data analyst]
JEE Physics has the lowest active percentage at 65.0%, with an average of 46 minutes.

[Student messaging writer]
Hey there! JEE Physics might seem challenging, but remember, every minute counts. Keep studying and stay positive!

[Message reviewer]
FIX - The current message does not accurately reflect the data provided in the context. The correct information should be that JEE Physics has the lowest active percentage at 65.0% and an average of 46 minutes.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Removes emoji from the model's replies, so the output prints cleanly.
- **Line 5** `kickoff()` runs the tasks in order: find, then write, then review.
- **Line 6** `tasks_output` keeps every agent's result, not only the last one.
- The analyst picked **JEE Physics at 65%**: wrong. 65% isn't even close to the lowest; NEET Chemistry is 31%.
- The writer trusted the analyst. The reviewer said FIX, but only because the message lacks the numbers. It repeated the wrong course as "the correct information".

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no. One early mistake flowed through all three agents, and the reviewer confirmed it.

### <font color='green'>Extending it: what each agent received</font>

```python
for c in CALLS:
    print(c["agent"], "|", c["prompt_chars"], "characters in |", len(c["reply"]), "out")
```

**Output**

```
Learning data analyst | 767 characters in | 85 out
Student messaging writer | 603 characters in | 117 out
Message reviewer | 764 characters in | 210 out
```

#### <font color='#c2410c'>Code Explanation</font>

- The wrapper records each model call in `CALLS`. Three agents meant three calls.
- The writer received 603 characters: its own role, its task and the analyst's sentence. It never saw the facts, so it couldn't notice the error.

### <font color='green'>Extending it: how CrewAI turns a role into a prompt</font>

```python
print(CALLS[0]["messages"][0]["content"][:400])
```

**Output**

```
You are Learning data analyst. You compare percentages carefully and always quote the exact figures.
Your personal goal is: Find which course most needs attention, using only the numbers given
```

#### <font color='#c2410c'>Code Explanation</font>

- `role`, `backstory` and `goal` become the system message: "You are ... Your personal goal is ...".
- Telling a model it "compares carefully" doesn't make a 1.5B model able to find a minimum among six numbers. A role shapes tone and focus; it doesn't add skill.

| Role | Its job | Did it | Why |
|:--|:--|:-:|:--|
| Analyst | find the lowest course | no | picking the smallest of six numbers in text is hard for a small model |
| Writer | 2 warm sentences | yes, for the course it was given | it only sees the analyst's sentence |
| Reviewer | catch mistakes | no | it checks against the analyst, who was wrong |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
tasks = ["find", "write", "review"]
owner = {"find": "analyst", "write": "writer", "review": "reviewer"}
print([owner[t] for t in tasks][-1], len(set(owner.values())))
```

**Options:**
- A) analyst 3
- B) reviewer 1
- C) review 3
- D) reviewer 3

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `[-1]` takes the last owner.
- **B)** Wrong: the three owners are different, so the set has 3.
- **C)** Wrong: the list holds owners, not task names.
- **D)** Correct: the last task belongs to the reviewer, and there are 3 distinct agents.

---

## <font color='blue'>Topic 4: Judge the Crew's Answer and Fix the Step That Went Wrong</font> `24 min`

> <font color='purple'>**Where should the fix go: in the reviewer, or in the analyst?**</font>

### <font color='green'>Example: one agent vs the crew</font>

```python
print("single agent :", len(solo.raw.split()), "words")
print("crew         :", len(result.tasks_output), "outputs,", len(CALLS), "model calls")
print("reviewer said:", result.raw.split()[0])
```

**Output**

```
single agent : 48 words
crew         : 3 outputs, 3 model calls
reviewer said: FIX
```

#### <font color='#c2410c'>Code Explanation</font>

- The crew cost three times the calls and got the course wrong. The single agent got the course right, but nobody checked its message. Neither is reliable yet.
- The crew's value so far: we can see *which* role failed. Let's fix that role.

### <font color='green'>Extending it: give the reviewer the facts</font>

**Predict before running: What will happen?**

```python
review2 = Task(description="Facts: " + facts + "\nCheck the message against these facts, not only the analyst. Reply APPROVED and the message, or FIX and the correct course with its active %.",
               expected_output="APPROVED or FIX with the correct course", agent=reviewer)
r2 = Crew(agents=[analyst, writer, reviewer], tasks=[find, write, review2]).kickoff()
print(r2.tasks_output[0].raw)
print(re.sub(EMOJI, "", r2.tasks_output[-1].raw).strip())
```

**Output**

```
JEE Physics has the lowest active percentage at 65.0%, with an average of 46 minutes.
FIX with the correct course: JEE Physics has the lowest active percentage at 65.0%, with an average of 46 minutes. Remember, every minute counts in preparation for JEE Physics. Stay focused and keep practicing to improve your performance. Good luck!
```

#### <font color='#c2410c'>Code Explanation</font>

- The reviewer now had all six numbers, and still agreed with JEE Physics. Same model, same weakness: adding another LLM to check an LLM didn't help.

### <font color='green'>Extending it: compute the finding in code</font>

**Predict before running: What will happen?**

```python
given = f"Computed by code: the lowest course is {low['course']} at {low['active_pct']}% active, {low['avg_minutes']} min average."
find3 = Task(description=given + "\nRepeat this finding in one sentence.", expected_output="One sentence: course, active %, average minutes", agent=analyst)
review3 = Task(description=given + "\nCheck the message is about this course. Reply APPROVED and the message, or FIX and the problem.",
               expected_output="APPROVED or FIX, then the message or the problem", agent=reviewer)
r3 = Crew(agents=[analyst, writer, reviewer], tasks=[find3, write, review3]).kickoff()
for t in r3.tasks_output:
    print(f"[{t.agent}]\n{re.sub(EMOJI, '', t.raw).strip()}\n")
```

**Output**

```
[Learning data analyst]
The course with the highest percentage of activity (NEET Chemistry) has an active rate of 31.0%, while its average time spent on tasks is 23 minutes.

[Student messaging writer]
"Hey there! Just wanted to remind you all about our NEET Chemistry course. Keep up the great work and don't forget to manage your study sessions efficiently. Let's make this semester count!"

[Message reviewer]
FIX - The current message does not mention the NEET Chemistry course or its details related to the active rate and average time spent on tasks. It should include these specific information points to ensure accuracy.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The exact work, finding the minimum, is done by `low` from Topic 1. The analyst's task is now to restate it.
- The course and numbers are now right all the way down. The analyst still calls 31% the "highest", and the writer wrote 4 sentences, not 2.
- The reviewer says FIX and claims the message doesn't mention NEET Chemistry, which is false. An LLM reviewer can be wrong in both directions.

### <font color='green'>Extending it: check in code</font>

```python
msg = r3.tasks_output[1].raw
print("course named:", low["course"] in msg, "| reviewer:", r3.raw.split()[0])
```

**Output**

```
course named: True | reviewer: FIX
```

#### <font color='#c2410c'>Code Explanation</font>

- A one-line code check gets the right answer where the reviewer agent didn't. Keep the reviewer for tone and promises; use code for facts.

| Version | Course in message | Reviewer verdict | Right? |
|:--|:--|:-:|:--|
| One agent | NEET Chemistry | none | right course, unsuitable message |
| Crew | JEE Physics | FIX (for the wrong reason) | no |
| Crew, reviewer given facts | JEE Physics | FIX, still JEE Physics | no |
| Crew, finding computed in code | NEET Chemistry | FIX (false alarm) | course right; tone needs a person |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
outs = ["Course X has 31% active", "Come back!", "APPROVED Come back!"]
print(outs[-1].startswith("APPROVED"), len(outs))
```

**Options:**
- A) False 3
- B) True 3
- C) True 1
- D) APPROVED 3

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the last output starts with "APPROVED".
- **B)** Correct: `startswith` returns True, and there are 3 outputs, one per task.
- **C)** Wrong: `len(outs)` counts all three outputs.
- **D)** Wrong: `startswith` returns a bool, not the word.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**When is a crew worth it?**</font>

### <font color='green'>Outcome</font>

| Question | What we saw |
|:--|:--|
| Did roles make the answer more reliable? | No: the crew picked the wrong course, and the reviewer agreed |
| What did roles give us? | One output per job, so we could see the analyst was the weak step |
| What fixed the course? | Computing the lowest course in code and giving it to the crew |
| What still needs a person? | Message length and tone; the reviewer's false alarm |

> <font color='green'>**Therefore,**</font> a crew splits a job into roles, each with its own instructions and output. That made the failure easy to find: the analyst, not the writer. But giving a model a role doesn't give it a skill, and a reviewer built from the same model repeats the same mistakes. The crew became useful once exact work moved to code and the agents did the language work.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| What a multi-agent system is | Several agents, each with a role and a task, whose outputs feed each other toward one goal. |
| Defining roles and tasks in CrewAI | `Agent(role, goal, backstory, llm)` and `Task(description, expected_output, agent)`. |
| Assigning diverse roles | Roles become system prompts. They shape focus and tone, not ability. |
| Setting up a crew for a goal | `Crew(agents, tasks).kickoff()`; read every `tasks_output`, compute facts in code, check facts in code. |
| **Practical value** | You can build a crew and tell which role to fix when it fails. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
