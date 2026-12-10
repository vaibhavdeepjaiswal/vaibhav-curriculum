# <font color='#1d4ed8'>Lecture Script: Prompt Engineering Practice: A Guided Analytical Workflow</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Turn a vague question into sub-questions the data can answer | Combine prompting techniques across an end-to-end task | 26 |
| 2 | Label 120 comments with a prompt, then check the labels | Keep verification in the loop throughout | 28 |
| 3 | Compute facts in Python, then ask for the written insight | Move from a raw question to prompted analysis to written insight | 30 |
| 4 | Fix the draft and hand over the finished workflow | Deliver a small AI-assisted analytical workflow | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Every model reply in this lecture is a real reply from the open model Qwen2.5-1.5B-Instruct, run on a CPU and saved to `data/model_replies.json`, `model_replies2.json` and `model_replies3.json` by the scripts `data/run_llm.py`, `run_llm2.py` and `run_llm3.py`. The 124 calls took about 16 minutes, so the lecture reads the saved replies. Nothing has been edited: the mistakes you will see are the model's own. Learners have used role, few-shot and JSON-output prompts in the previous sessions; this session puts them together.

---

## <font color='blue'>Scenario</font>

SkyLine is an IndiGo-style airline flying three busy routes. Its customer-experience team collects a rating (1 to 5) and a short comment after each flight. A supervisor has also written a topic for each comment by hand, which the team keeps for checking.

| feedback_id | route | rating | comment | checked_topic |
|:--|:--|:-:|:--|:--|
| FB7001 | BOM-BLR | 1 | Checked bag was delivered to the wrong belt. | baggage |

> <font color="red">**🎯 Instructor Note**</font> IndiGo is only the setting. Don't say it uses this process or data. The 120 comments in `data/skyline_feedback.csv` are invented for teaching. DEL-BOM is Delhi-Mumbai, DEL-BLR is Delhi-Bengaluru and BOM-BLR is Mumbai-Bengaluru.

---

## <font color='blue'>Problem Statement</font>

The customer-experience head asks: "Why are people unhappy with our Delhi-Mumbai flights?" An analyst pastes the question into a chatbot and forwards the confident answer. It blames overcrowding, ticket prices and airport connectivity. None of those appear anywhere in the feedback.

> <font color='purple'>**How do we use a model at each step of an analysis without passing on things the data never said?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A model writes a 3-sentence summary and every number in it is correct. Is the summary safe to send?" Options: "Yes", "Only if the numbers came from our data", "Not yet: the words need checking too", "Not sure". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know role prompts, few-shot examples, JSON output, the csv module and dictionaries. Each new step is explained when we first use it.

| Topic | Prompting technique | Verification step |
|:-:|:--|:--|
| 1 | role prompt that refines the question | check every sub-question against the columns |
| 2 | few-shot prompt with JSON output | parse every reply, spot-check against hand labels |
| 3 | facts-first prompt | number check and claim check on the draft |
| 4 | feedback prompt that asks for a rewrite | check again; the analyst writes the final wording |

---

## <font color='blue'>How: From a Raw Question to a Checked Insight</font>

```mermaid
flowchart LR
    A["Topic 1<br>Refine the question"] --> B["Topic 2<br>Label and check"]
    B --> C["Topic 3<br>Facts, then insight"]
    C --> D["Topic 4<br>Fix and deliver"]
    D --> E["Closing<br>Checked answer"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Turn a Vague Question into Sub-questions the Data Can Answer</font> `26 min`

> <font color='purple'>**What does our data actually contain?**</font>

### <font color='green'>Example: load the feedback and the saved replies</font>

```python
import csv, json, re
from collections import Counter
rows = list(csv.DictReader(open("skyline_feedback.csv", encoding="utf-8")))
saved = json.load(open("model_replies.json", encoding="utf-8"))
print(len(rows), "comments |", list(rows[0]))
print(Counter(r["route"] for r in rows))
```

**Output**

```
120 comments | ['feedback_id', 'route', 'rating', 'comment', 'checked_topic']
Counter({'DEL-BOM': 45, 'DEL-BLR': 38, 'BOM-BLR': 37})
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `Counter` counts how often each value appears.
- **Line 4** The saved model replies, keyed by step name.
- **Line 6** 45 of the 120 comments are about Delhi-Mumbai.

### <font color='green'>Extending it: ask the model to refine the question</font>

**Predict before running: What will happen?**

The prompt combines a **role** (system message) with the raw question and a description of the data:

```text
System: You are a careful data analyst at an airline.
User:   Raw question from the customer-experience head: 'Why are people unhappy with our Delhi-Mumbai flights?'
        Our data: feedback_id, route (DEL-BOM, DEL-BLR, BOM-BLR), rating (1-5), comment (free text).
        Rewrite the raw question as 3 measurable sub-questions that this data can answer. Number them.
```

```python
print(saved["refine"])
```

**Output**

```
Sure! Here are three measurable sub-questions based on the provided data:

1. **Sub-question 1:** What is the average rating given by customers for Delhi-Mumbai flights?
   - This will help us understand the overall sentiment of the flight experience.

2. **Sub-question 2:** How does the rating differ between different routes (DEL-BOM vs. DEL-BLR)?
   - This will allow us to identify if there are specific issues related to certain routes or times of day.

3. **Sub-question 3:** Which comments most frequently mention dissatisfaction regarding Delhi-Mumbai flights?
   - This will provide insights into common complaints and areas where improvements might be needed.
```

#### <font color='#c2410c'>Code Explanation</font>

- Sub-questions 1 and 2 are measurable with our columns. Comparing routes is a good idea: a low rating means more next to the other routes.
- Sub-question 2 also promises insight into "times of day". There is no time column.
- Sub-question 3 is vague: "most frequently mention dissatisfaction" needs a topic for each comment first.

### <font color='green'>Extending it: check the sub-questions against the columns</font>

```python
cols = list(rows[0])
print("columns:", cols)
print("any time-of-day column?", any("time" in c or "hour" in c for c in cols))
```

**Output**

```
columns: ['feedback_id', 'route', 'rating', 'comment', 'checked_topic']
any time-of-day column? False
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `any()` is True if at least one column name contains "time" or "hour". None does, so time of day is dropped.

The analyst keeps the good parts and writes the final sub-questions:

| Sub-question | Columns used |
|:--|:--|
| 1. What is the average rating on each route? | route, rating |
| 2. Which topics do comments mention, and how often on each route? | route, comment (topic from a prompt) |
| 3. How are comments about the top topic rated? | rating, topic |

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
c = Counter(["DEL-BOM", "BOM-BLR", "DEL-BOM"])
print(c["DEL-BOM"], c["DEL-BLR"])
```

**Options:**
- A) 2 1
- B) An error, because DEL-BLR is not in the list
- C) 2 0
- D) 1 0

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: DEL-BLR does not appear in the list.
- **B)** Wrong: a `Counter` returns 0 for a missing value instead of raising an error.
- **C)** Correct: DEL-BOM appears twice and DEL-BLR never.
- **D)** Wrong: DEL-BOM appears twice.

---

## <font color='blue'>Topic 2: Label 120 Comments with a Prompt, then Check the Labels</font> `28 min`

> <font color='purple'>**How do we get a topic for every comment, and know the topics are right?**</font>

### <font color='green'>Example: a few-shot prompt with JSON output</font>

The prompt gives one example per topic and asks for JSON only. It was sent once for each of the 120 comments:

```text
Classify the main topic of an airline passenger comment.
Reply with only JSON: {"topic": "<one of delay, crew, food, baggage, seat>"}
Examples:
Comment: Flight was 2 hours late. -> {"topic": "delay"}
Comment: The steward was rude. -> {"topic": "crew"}
Comment: The meal was cold. -> {"topic": "food"}
Comment: My suitcase was damaged. -> {"topic": "baggage"}
Comment: No legroom at all. -> {"topic": "seat"}
Comment: <the comment> ->
```

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask: "Out of 120 replies, how many will be valid JSON?"

```python
topic, bad = {}, []
for fid, reply in saved["labels"].items():
    try:
        topic[fid] = json.loads(reply)["topic"]
    except (json.JSONDecodeError, KeyError):
        bad.append(fid)
print(len(topic), "parsed |", len(bad), "failed |", Counter(topic.values()))
```

**Output**

```
120 parsed | 0 failed | Counter({'delay': 40, 'food': 25, 'baggage': 21, 'seat': 18, 'crew': 16})
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `json.loads()` turns the reply into a dictionary. A reply that is not JSON, or has no "topic" key, goes to `bad` instead of stopping the loop.
- All 120 replies parsed. The first verification check is "did every reply have the shape we asked for?"

### <font color='green'>Extending it: spot-check against hand labels</font>

> <font color='purple'>**Valid JSON is not the same as a correct label. How do we check that?**</font>

```python
sample = rows[:20]
agree = sum(topic[r["feedback_id"]] == r["checked_topic"] for r in sample)
print("spot check:", agree, "of", len(sample))
print("all rows  :", sum(topic[r["feedback_id"]] == r["checked_topic"] for r in rows), "of", len(rows))
```

**Output**

```
spot check: 20 of 20
all rows  : 120 of 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** Compare the model's topic with the supervisor's hand label for the first 20 comments.
- **Line 4** Here every comment has a hand label, so we can check all 120. Usually you hand-label a sample of 20 or so, and trust the labels only if the sample agrees.
- These comments are short and each has one clear topic, so a small model does well. Longer, mixed comments would need a larger sample.

> <font color="red">**🎯 Instructor Note**</font> Stress that the 120 of 120 is a measured result, not an assumption. If the spot check had found 14 of 20, the team would improve the prompt before going further.

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
replies = ['{"topic": "food"}', 'Topic: food', '{"topic": "seat"}']
ok = 0
for r in replies:
    try: json.loads(r); ok += 1
    except json.JSONDecodeError: pass
print(ok)
```

**Options:**
- A) 2
- B) 3
- C) 1
- D) An error on the second reply

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the first and third replies are valid JSON; the second is plain text.
- **B)** Wrong: "Topic: food" is not JSON.
- **C)** Wrong: two replies parse.
- **D)** Wrong: the `except` catches the error and the loop continues.

---

## <font color='blue'>Topic 3: Compute Facts in Python, then Ask for the Written Insight</font> `30 min`

> <font color='purple'>**Who should calculate the numbers: Python or the model?**</font>

### <font color='green'>Example: the facts</font>

**Predict before running: What will happen?**

```python
for route in ["DEL-BOM", "DEL-BLR", "BOM-BLR"]:
    rr = [r for r in rows if r["route"] == route]
    avg = sum(int(r["rating"]) for r in rr) / len(rr)
    d = sum(topic[r["feedback_id"]] == "delay" for r in rr)
    print(f"{route}  comments {len(rr)}  avg rating {avg:.2f}  delay {d} ({d / len(rr):.0%})")
dl = [r for r in rows if topic[r["feedback_id"]] == "delay"]
print("delay comments:", len(dl), "| ratings seen:", sorted({r["rating"] for r in dl}))
```

**Output**

```
DEL-BOM  comments 45  avg rating 2.07  delay 23 (51%)
DEL-BLR  comments 38  avg rating 2.53  delay 9 (24%)
BOM-BLR  comments 37  avg rating 2.70  delay 8 (22%)
delay comments: 40 | ratings seen: ['1', '2']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** Uses the topics from the checked labels in Topic 2.
- **Line 5** `:.0%` prints a fraction as a whole-number percentage.
- **Line 7** A set `{...}` keeps each rating once: delay comments are only ever rated 1 or 2.
- These answer all three sub-questions. DEL-BOM has the lowest rating, and half its comments are about delays, against about a quarter on the other routes (17 of 75, or 23%, together).

<p align="center"><img src="images/workflow_01_topics.png" alt="Stacked bar chart of comment topics by route: delay is 51 percent of DEL-BOM comments against 24 percent on DEL-BLR and 22 percent on BOM-BLR; average ratings 2.07, 2.53 and 2.70" width="900"></p>

### <font color='green'>Extending it: what the model says with no data</font>

```python
s2 = json.load(open("model_replies2.json", encoding="utf-8"))
print(s2["no_data"])
```

**Output**

```
People may be unhappy with Delhi-Mumbai flights due to frequent delays, overcrowding on board, poor service from the staff, and inconsistent flight schedules that can lead to missed connections or additional travel time. Additionally, issues such as high ticket prices compared to other airlines, limited amenities, and sometimes unreliable connectivity between airports could contribute to dissatisfaction among passengers.
```

#### <font color='#c2410c'>Code Explanation</font>

- This is the reply to the raw question alone, as in the Problem Statement. It lists seven reasons; only delays is supported by our data. The rest are general guesses about airlines.

### <font color='green'>Extending it: facts first, then check the draft</font>

The facts-first prompt gives the model only our numbers:

```text
Facts from 120 passenger comments:
- Average rating (1-5): DEL-BOM 2.07, DEL-BLR 2.53, BOM-BLR 2.70.
- DEL-BOM: 23 of 45 comments are about delays (51%).
- Other two routes: 17 of 75 comments are about delays (23%).
- All 40 delay comments have a rating of 1 or 2.
Write 3 sentences for the customer-experience head explaining why Delhi-Mumbai
passengers are unhappy. Use only the facts above and quote the numbers.
```

```python
ALLOWED = {"120", "1", "2", "5", "2.07", "2.53", "2.70", "2.7", "23", "45", "51", "17", "75", "40"}
CLAIMS = ["cancel", "DEL-BLR", "delayed flights", "flights are delayed"]
def check(text):
    nums = [n for n in re.findall(r"\d+(?:\.\d+)?", text) if n not in ALLOWED]
    claims = [c for c in CLAIMS if c.lower() in text.lower()]
    return {"unknown numbers": nums, "unsupported claims": claims}
print(s2["insight"])
print(check(s2["insight"]))
```

**Output**

```
Delhi-Mumbai passengers are experiencing significant dissatisfaction with their travel experience due to frequent delays on both DEL-BOM and DEL-BLR flights. The majority of these delays account for nearly half of all flight cancellations, as indicated by the high percentage of delayed flights in both routes (51% for DEL-BOM and 23% for other routes). Additionally, all reported delays receive low ratings, with none rated higher than 2 out of 5 stars, highlighting the severity of the issue among customers.
{'unknown numbers': [], 'unsupported claims': ['cancel', 'DEL-BLR', 'delayed flights']}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `re.findall()` pulls every number out of the text; any number not in our facts is flagged.
- **Line 5** Each phrase in `CLAIMS` is something the analyst found when reading the draft, and the check now catches it on every later draft.
- **Every number is correct**, so a number check alone would pass this draft.
- But the words are wrong: there is no data on cancellations; DEL-BLR is Delhi-Bengaluru, not Delhi-Mumbai; and 51% is a share of **comments**, not of flights.

> <font color="red">**🎯 Instructor Note**</font> Make clear that the claim list came from a person reading the draft. Code repeats the check; it doesn't replace the first reading.

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
print(check("DEL-BOM has 23 delay comments and an average of 2.07."))
```

**Options:**
- A) {'unknown numbers': ['23'], 'unsupported claims': []}
- B) {'unknown numbers': [], 'unsupported claims': ['DEL-BOM']}
- C) {'unknown numbers': ['2.07'], 'unsupported claims': []}
- D) {'unknown numbers': [], 'unsupported claims': []}

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: 23 is in `ALLOWED`.
- **B)** Wrong: DEL-BOM is not in `CLAIMS`; only DEL-BLR is.
- **C)** Wrong: 2.07 is in `ALLOWED`.
- **D)** Correct: both numbers are known facts and no flagged phrase appears.

---

## <font color='blue'>Topic 4: Fix the Draft and Hand Over the Finished Workflow</font> `24 min`

> <font color='purple'>**Can the model fix its own draft if we tell it what is wrong?**</font>

### <font color='green'>Example: a feedback prompt</font>

The same conversation continues with the model's draft and this message:

```text
Three problems in your draft:
1. 'Cancellations' are not in the facts. Remove them.
2. DEL-BLR is Delhi-Bengaluru, not Delhi-Mumbai. Only DEL-BOM is Delhi-Mumbai.
3. 51% and 23% are shares of comments, not of flights.
Rewrite the 3 sentences.
```

**Predict before running: What will happen?**

```python
s3 = json.load(open("model_replies3.json", encoding="utf-8"))
print(s3["revised"])
print(check(s3["revised"]))
```

**Output**

```
Delhi-Mumbai passengers are unhappy because they frequently encounter delays on both DEL-BOM and DEL-BLR flights. Nearly half of all DEL-BOM flights are delayed, resulting in a high share of delayed flights overall. None of the reported delays received a rating higher than 2 out of 5 stars, indicating the severity of the problem.
{'unknown numbers': [], 'unsupported claims': ['DEL-BLR', 'delayed flights', 'flights are delayed']}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The same check runs on the rewrite.
- The model fixed one problem of three: cancellations are gone. It still blames DEL-BLR and still turns comments into flights.
- A small model can't reliably follow corrections. The analyst now writes the final sentences from the facts.

### <font color='green'>Extending it: the analyst's final insight</font>

```python
final = ("On DEL-BOM, 23 of 45 comments (51%) are about delays, against 17 of 75 (23%) on our other two routes. "
         "All 40 delay comments are rated 1 or 2, and DEL-BOM has the lowest average rating, 2.07 out of 5. "
         "Delays are the first thing to fix on Delhi-Mumbai.")
print(check(final))
```

**Output**

```
{'unknown numbers': [], 'unsupported claims': []}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** Every number comes from the facts in Topic 3, and each sentence says what was counted: comments, not flights.
- **Line 4** The final text passes the same check as the model's drafts.

The finished workflow, ready to rerun next month:

| Step | Model does | Analyst or code checks |
|:--|:--|:--|
| Refine | suggests sub-questions | keep only what the columns support |
| Label | few-shot JSON topic per comment | all replies parse; spot check against hand labels |
| Facts | nothing | Python counts and averages |
| Insight | drafts 3 sentences from the facts | number check, claim check, a human read |
| Fix | rewrites from feedback | check again; the analyst owns the final wording |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
print(check("Ratings fell to 1.9 on DEL-BOM."))
```

**Options:**
- A) {'unknown numbers': [], 'unsupported claims': []}
- B) {'unknown numbers': ['1.9'], 'unsupported claims': []}
- C) {'unknown numbers': ['1', '9'], 'unsupported claims': []}
- D) {'unknown numbers': ['1.9'], 'unsupported claims': ['DEL-BOM']}

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 1.9 is not one of our facts.
- **B)** Correct: the pattern reads 1.9 as one number, and it isn't in `ALLOWED`.
- **C)** Wrong: `(?:\.\d+)?` keeps the decimal part with the number.
- **D)** Wrong: DEL-BOM is not a flagged phrase.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What does the customer-experience head receive now?**</font>

### <font color='green'>Outcome</font>

| Approach | What came out | Supported by data? |
|:--|:--|:--|
| Raw question to a chatbot | 7 reasons, including prices and connectivity | only delays |
| Refined sub-questions | 3 questions; time of day removed | yes, after the column check |
| Few-shot labels | 120 topics, 0 parse failures | 120 of 120 match hand labels |
| Facts-first draft | correct numbers, wrong claims | no: cancellations, DEL-BLR, "flights" |
| Feedback rewrite | 1 of 3 problems fixed | no |
| Analyst's final insight | 3 sentences from the facts | yes |

> <font color='green'>**Therefore,**</font> the forwarded chatbot answer named six causes our feedback never mentions. Using the model at each step, with a check after each one, gave a short, true answer: half of Delhi-Mumbai comments are about delays (51% against 23% on other routes), every delay comment is rated 1 or 2, and DEL-BOM has the lowest rating at 2.07. The model did most of the labelling work; Python did the counting; the analyst checked and owned the final words.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Not yet: the words need checking too". The facts-first draft had every number right and three wrong claims.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Combining prompting techniques | A role prompt refines the question, a few-shot JSON prompt labels the data, a facts-first prompt drafts the insight. |
| Raw question to written insight | Refine, label, compute facts in Python, then write; each step's output is the next step's input. |
| Verification in the loop | Check sub-questions against columns, replies against the requested format, labels against a hand-labelled sample, drafts for numbers and claims. |
| Delivering a small workflow | Saved prompts, saved replies, a `check()` function and a step table that someone else can rerun. |
| **Practical value** | The head receives three sentences that the data supports, instead of a guess about overcrowding and prices. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
