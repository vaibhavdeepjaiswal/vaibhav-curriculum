# <font color='#1d4ed8'>Lecture Script: Meet the LLM: What It Is and How to Prompt It</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | See what a chat model is doing when it replies | Explain what a large language model is and does, at a high level | 22 |
| 2 | Paste 120 orders into a chat and ask a question | Use an LLM such as ChatGPT or Claude through a chat interface for an analytical task | 30 |
| 3 | Rewrite a vague question as a clear, specific prompt | Write a clear, specific first prompt | 34 |
| 4 | Check the reply, and learn where LLMs help and where they slip | Recognise what LLMs are good and bad at for data work | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Keep a chat tool such as ChatGPT, Claude or Gemini open on screen next to Colab. Run each prompt live. The replies in this script are **example replies**: the wording you get will differ, so point at the parts that matter, not the exact words.
> All Python outputs below come from a real Python 3 run.

---

## <font color='blue'>Scenario</font>

QuickBite is a Swiggy-style food delivery app in Bengaluru. Its operations team looks at last week's 120 orders across five areas: Koramangala, Indiranagar, HSR Layout, Whitefield and Jayanagar. Each order has an area, a cuisine, the delivery time in minutes, and the customer's rating from 1 to 5.

| order_id | area | cuisine | delivery_min | rating |
|:--|:--|:--|:-:|:-:|
| QB7001 | HSR Layout | Chinese | 34 | 4 |
| QB7002 | Jayanagar | Chinese | 31 | 4 |

The team can add 4 extra delivery riders next week, all in one area.

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting. Don't say it uses this data. The 120 orders in `data/quickbite_orders.csv` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

An analyst pasted all 120 orders into a chatbot and typed one line: "Which area has the slowest deliveries?" The reply named Koramangala, pointing at two orders that took 56 minutes. The team sent the 4 riders there.

A week later, the weekly report still showed Whitefield as the slowest area on average. Its customers waited 37.4 minutes per order against 35.9 in Koramangala.

> <font color='purple'>**What is the chatbot actually doing, how do we ask it the question we really mean, and how do we know when to trust the answer?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Was the chatbot wrong to say Koramangala?" Options: "Yes, it made a mistake", "No, the question was unclear", "It needed more data", "Chatbots can't do data work". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know strings, f-strings, lists and dictionaries. Today we add a chat tool and one library. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `tiktoken` | count the tokens a model reads |
| 2 | a chat interface, `csv` | paste data in and ask a question |
| 3 | a prompt built from parts with an f-string | context, task, format and rules |
| 4 | a dictionary of lists | recompute the answer to check the reply |

---

## <font color='blue'>How: From Vague Question to Checked Answer</font>

```mermaid
flowchart LR
    A["Topic 1<br>What an LLM does"] --> B["Topic 2<br>Ask in a chat"]
    B --> C["Topic 3<br>Write a specific prompt"]
    C --> D["Topic 4<br>Check the reply"]
    D --> E["Closing<br>Where the riders go"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: See What a Chat Model Is Doing When It Replies</font> `22 min`

> <font color='purple'>**When you type a question into ChatGPT or Claude, what happens to it?**</font>

A **large language model (LLM)** is a program trained on a huge amount of text to predict the next piece of text. A chat tool such as ChatGPT or Claude wraps an LLM in a chat window. When you send a message, the model reads it as **tokens**, small pieces of text, and writes its reply one token at a time, each time picking a likely next token.

Four facts follow from that:

| Fact | What it means for you |
|:--|:--|
| It predicts likely text | A reply can sound confident and still be wrong |
| It only knows what it was trained on, up to a cut-off date | It doesn't know today's prices or your company's data, unless you paste them in |
| It reads a limited number of tokens at once, its **context window** | Very large pastes can be cut or skimmed |
| It fills gaps in your question with the most likely meaning | A vague question gets a guess at what you meant |

### <font color='green'>Example: how many tokens is our question?</font>

> <font color='purple'>**A model reads tokens, not words. How many tokens is our one-line question?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask for a guess. Most say 6, one per word. The "?" is its own token.

```python
import tiktoken
enc = tiktoken.get_encoding("o200k_base")
question = "Which area has the slowest deliveries?"
print(len(question.split()), "words,", len(enc.encode(question)), "tokens")
```

**Output**

```
6 words, 8 tokens
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `o200k_base` is the tokenizer of recent OpenAI models. Other companies' models use their own, with similar counts for English.
- **Line 4** `.encode()` turns text into token ids, and `len()` counts them.

### <font color='green'>Extending it: how big is the data we paste?</font>

> <font color='purple'>**What does the model receive when we paste the whole file?**</font>

```python
import csv
rows = list(csv.reader(open("quickbite_orders.csv", encoding="utf-8")))
paste = "\n".join(",".join(r) for r in rows)
print(len(rows) - 1, "orders,", len(paste), "characters,", len(enc.encode(paste)), "tokens")
print(paste[:95])
```

**Output**

```
120 orders, 3932 characters, 1717 tokens
order_id,area,cuisine,delivery_min,rating
QB7001,HSR Layout,Chinese,34,4
QB7002,Jayanagar,Chine
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `csv.reader` reads each line of the file as a list of fields.
- **Line 3** Join each row's fields with commas and the rows with new lines. This is the text you would copy and paste.
- **Line 4** 120 orders are about 1,700 tokens: small for today's models, which read tens of thousands at once.

> <font color='green'>**Result**</font> The whole week fits in one message. The model sees every row, as text. It does not run a calculation unless the chat tool gives it a way to.

### <font color='purple'>Quiz 1</font>

**Question:** Which statement about a chat LLM is true?

**Options:**
- A) It looks up the answer in a database of facts
- B) It always runs your numbers through a calculator
- C) It knows your company's latest sales figures
- D) It writes its reply one token at a time, picking likely next tokens

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: it has no fact database. It produces likely text based on its training.
- **B)** Wrong: some chat tools can run code, but the model on its own predicts text.
- **C)** Wrong: it only sees your data if you paste or upload it.
- **D)** Correct: that is the core job of an LLM.

---

## <font color='blue'>Topic 2: Paste 120 Orders into a Chat and Ask a Question</font> `30 min`

> <font color='purple'>**How do we use a chat tool for a real analysis question?**</font>

Four moves for a chat-based analysis:

1. Know your data first: what the columns are and what one row means.
2. Paste or upload the data.
3. Ask the question.
4. Read the reply and check it.

### <font color='green'>Example: know the data before you ask</font>

> <font color='purple'>**What does one order look like, and which areas are there?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what type `delivery_min` will be. Answer: a string, `'34'`, because the CSV reader gives text.

```python
import csv
rows = list(csv.DictReader(open("quickbite_orders.csv", encoding="utf-8")))
print(rows[0])
print(len(rows), "orders")
print(sorted(set(r["area"] for r in rows)))
```

**Output**

```
{'order_id': 'QB7001', 'area': 'HSR Layout', 'cuisine': 'Chinese', 'delivery_min': '34', 'rating': '4'}
120 orders
['HSR Layout', 'Indiranagar', 'Jayanagar', 'Koramangala', 'Whitefield']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `csv.DictReader` gives one dictionary per row, with the column names as keys.
- **Line 5** `set()` keeps each area once, and `sorted()` puts them in order. There are exactly 5 areas.

### <font color='green'>Extending it: ask the chat, the way the analyst did</font>

> <font color='purple'>**What comes back when we paste the data and ask one short question?**</font>

The prompt the analyst typed, with the 120 rows pasted below it:

```text
Which area has the slowest deliveries?

order_id,area,cuisine,delivery_min,rating
QB7001,HSR Layout,Chinese,34,4
... (all 120 rows)
```

**Example reply** (wording will vary):

```text
Koramangala has the slowest deliveries. Several orders there took far
longer than anywhere else, including two orders of 56 minutes and two of
48 minutes. You may want to look at rider availability in Koramangala.
```

#### <font color='#c2410c'>Logic Explanation</font>

- The reply is fluent, and the facts it quotes are real: Koramangala does have the two 56-minute orders.
- But "slowest" can mean "the worst single orders" or "the longest wait on average". The question didn't say which, so the model picked one.
- Nothing in the reply shows an average for each area. We can't tell if it compared all five.

> <font color="red">**🎯 Instructor Note**</font> Run this live and compare your reply with the example. Some replies will say Whitefield. Ask the class: "If two people get two different answers to the same question, what is wrong?" Steer to: the question.

### <font color='purple'>Quiz 2</font>

**Question:** Before pasting data into a chat tool at work, what should you check first?

**Options:**
- A) Whether the data is allowed to leave the company, for example customer phone numbers
- B) Whether the file has more than 100 rows
- C) Whether the chatbot is in dark mode
- D) Whether the column names are in capitals

**Correct Answer:** A

**Explanation:**
- **A)** Correct: a chat tool sends your text to the provider's servers. Personal or confidential data needs permission, or should be removed first.
- **B)** Wrong: 120 rows fit easily. The number of rows is not the first concern.
- **C)** Wrong: the display has no effect on the answer.
- **D)** Wrong: column names can be in any case.

---

## <font color='blue'>Topic 3: Rewrite a Vague Question as a Clear, Specific Prompt</font> `34 min`

> <font color='purple'>**What does a model need from us to answer the question we really mean?**</font>

A clear first prompt has four parts:

| Part | Question it answers | For QuickBite |
|:--|:--|:--|
| **Context** | Who are you, and what is the situation? | An analyst at a food delivery app |
| **Task** | What exactly should it do, with which measure? | The highest **average** delivery time |
| **Format** | What should the reply look like? | A table: area, average, number of orders |
| **Rules** | What must it do or avoid? | Use only this data; say if unsure |

### <font color='green'>Example: build the prompt from its parts</font>

> <font color='purple'>**What does the full prompt look like, and how many tokens does it add?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask which word in the task fixes the analyst's problem. Answer: AVERAGE.

```python
context = "I am an analyst at a food delivery app in Bengaluru."
task = "Find the area with the highest AVERAGE delivery time."
fmt = "Reply with a table: area, average minutes (1 decimal), number of orders."
rules = "Use only the data below. If you are unsure, say so. Do not guess."
prompt = f"{context}\n{task}\n{fmt}\n{rules}\n\nDATA:\n"
print(prompt)
print(len(enc.encode(prompt + paste)), "tokens in total")
```

**Output**

```
I am an analyst at a food delivery app in Bengaluru.
Find the area with the highest AVERAGE delivery time.
Reply with a table: area, average minutes (1 decimal), number of orders.
Use only the data below. If you are unsure, say so. Do not guess.

DATA:

1778 tokens in total
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** One string per part, so each part can be changed on its own.
- **Line 5** An f-string joins them with new lines (`\n`), then adds a label for the data.
- **Line 7** The four parts add about 60 tokens to the 1,717 of data: a small cost for a much clearer question.

**Example reply** (wording will vary):

```text
| Area        | Average minutes | Orders |
|-------------|-----------------|--------|
| Whitefield  | 37.4            | 24     |
| Koramangala | 35.9            | 24     |
| HSR Layout  | 32.5            | 24     |
| Indiranagar | 29.9            | 24     |
| Jayanagar   | 29.4            | 24     |
Whitefield has the highest average delivery time.
```

#### <font color='#c2410c'>Logic Explanation</font>

- The task names the measure, so the model can't pick a different meaning of "slowest".
- The format asks for every area, so we can see the comparison, not just a winner.
- The rules ask it to stay inside our data and admit doubt, which cuts down made-up detail.

### <font color='green'>Extending it: ask a follow-up in the same chat</font>

> <font color='purple'>**The first reply is an average. What if we also care about the very late orders?**</font>

A chat keeps the earlier messages, so a follow-up can be short:

```text
Now, for each area, count the orders that took more than 40 minutes.
Same table format, one extra column.
```

#### <font color='#c2410c'>Logic Explanation</font>

- A good first prompt is clear, not perfect. Follow-ups refine it in small steps.
- Each follow-up asks for one change, so you can see what each change did.

### <font color='purple'>Quiz 3</font>

**Question:** A prompt has context and a task. A learner prints the parts that are still missing. What does this print?

```python
parts = ["Role", "Task", "Format"]
print(" + ".join(parts))
```

**Options:**
- A) RoleTaskFormat
- B) Role + Task + Format
- C) ['Role', 'Task', 'Format']
- D) Role, Task, Format

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: that would be `"".join(parts)`.
- **B)** Correct: `.join()` puts " + " between the items.
- **C)** Wrong: that is `print(parts)`, the list itself.
- **D)** Wrong: that would be `", ".join(parts)`.

---

## <font color='blue'>Topic 4: Check the Reply, and Learn Where LLMs Help and Where They Slip</font> `22 min`

> <font color='purple'>**The second reply looks right. How do we know?**</font>

Numbers in a reply are predicted text. When a decision rests on a number, recompute it.

### <font color='green'>Example: recompute the averages</font>

> <font color='purple'>**Does Python agree with the example reply's table?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what `int()` is for. Answer: the CSV gives text, and text can't be summed.

```python
import csv
rows = list(csv.DictReader(open("quickbite_orders.csv", encoding="utf-8")))
mins = {}
for r in rows:
    mins.setdefault(r["area"], []).append(int(r["delivery_min"]))
for area, m in mins.items():
    print(f"{area:<12} {sum(m) / len(m):5.1f} min  {len(m)} orders  max {max(m)}")
```

**Output**

```
HSR Layout    32.5 min  24 orders  max 37
Jayanagar     29.4 min  24 orders  max 34
Indiranagar   29.9 min  24 orders  max 39
Whitefield    37.4 min  24 orders  max 41
Koramangala   35.9 min  24 orders  max 56
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** Build a dictionary of lists: each area maps to all its delivery times.
- **Line 7** Average, count and maximum for each area. The averages match the example reply, so we can trust that table.

### <font color='green'>Extending it: both meanings of "slowest"</font>

> <font color='purple'>**Which area wins on average, and which has the most very late orders?**</font>

```python
avg = {}
for area, m in mins.items():
    avg[area] = sum(m) / len(m)
print(max(avg, key=avg.get))
for area, m in mins.items():
    print(f"{area:<12} {sum(x > 40 for x in m):>2} of {len(m)} orders over 40 min")
```

**Output**

```
Whitefield
HSR Layout    0 of 24 orders over 40 min
Jayanagar     0 of 24 orders over 40 min
Indiranagar   0 of 24 orders over 40 min
Whitefield    5 of 24 orders over 40 min
Koramangala   7 of 24 orders over 40 min
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `max(avg, key=avg.get)` gives the key with the largest value.
- **Line 6** `x > 40` is True or False for each order, and `sum()` counts the Trues.
- Whitefield is slowest on average. Koramangala has more orders over 40 minutes, 7 against 5. The first reply was not lying; it answered a different question.

<p align="center"><img src="images/ml_01_delivery_by_area.png" alt="Dot plot of all 120 delivery times by area with average lines: Koramangala's dots spread from 18 to 56 minutes with average 35.9, while Whitefield's sit tightly between 33 and 41 with the highest average, 37.4" width="900"></p>

### <font color='green'>What LLMs are good and bad at for data work</font>

| Good at | Bad at, or check every time |
|:--|:--|
| Explaining what a column or a method means | Exact arithmetic over many rows |
| Suggesting questions to ask of a dataset | Knowing facts after its cut-off date, or your private data you didn't share |
| Drafting code, SQL or a summary for you to review | Saying "I don't know"; it may invent a plausible number or source |
| Turning a result into a clear paragraph | Choosing what you meant when the question is vague |
| Spotting patterns to look at more closely | Keeping data private, unless your company has approved the tool |

### <font color='purple'>Quiz 4</font>

**Question:** An LLM reply says the average of these delivery times is 30.0 and the longest is 58. What does Python print?

```python
times = [30, 31, 29, 58]
print(round(sum(times) / len(times), 1), max(times))
```

**Options:**
- A) 30.0 58
- B) 37.0 58
- C) 37.0 31
- D) 148 58

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 30.0 ignores the 58. The reply's average is wrong, which is why we check.
- **B)** Correct: 148 ÷ 4 = 37.0, and the longest is 58.
- **C)** Wrong: `max()` gives 58, the largest value.
- **D)** Wrong: 148 is the sum, before dividing by 4.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Where should the 4 extra riders go?**</font>

<p align="center"><img src="images/ml_02_two_answers.png" alt="Two bar charts side by side: by average minutes Whitefield is highest at 37.4 and Koramangala second at 35.9; by orders over 40 minutes Koramangala is highest with 7 and Whitefield second with 5; the other three areas have none" width="900"></p>

### <font color='green'>Outcome</font>

| | Vague prompt | Specific prompt + check |
|:--|:--|:--|
| Question asked | "Which area has the slowest deliveries?" | Highest **average** delivery time, as a table, data only |
| Measure used | Left to the model; the example reply chose the worst single orders | Average per area, stated in the prompt |
| Areas shown in the reply | 1 | All 5, with order counts |
| Checked with Python | No | Yes: averages match, 37.4 vs 35.9 |
| Answer | Koramangala | Whitefield on average; Koramangala for very late orders, 7 against 5 |

> <font color='green'>**Therefore,**</font> the riders went to the wrong area because the question was vague, not because the chatbot failed. Naming the measure, asking for every area in a table, and recomputing the numbers in Python showed two separate problems. Whitefield is slow on every order, which more riders can fix. Koramangala has a few very late orders, which needs a look at those specific orders.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "No, the question was unclear" is the best answer. The reply's facts were true; it answered one reading of "slowest".

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| What an LLM is and does | It predicts the next token, one at a time, from its training. It sees only what you send, within its context window, and fills gaps with likely guesses. |
| Using a chat interface for analysis | Know the data, check it may be shared, paste it, ask, then read the reply critically. Follow-ups refine in small steps. |
| Writing a clear first prompt | Give context, a precise task with the measure named, a reply format, and rules such as "use only this data". |
| Good and bad at for data work | Good at explaining, drafting and suggesting. Weak at exact arithmetic, recent or private facts, and vague questions. Recompute any number a decision depends on. |
| **Practical value** | A clear prompt plus a 6-line check turned one confident but partial answer into two clear actions: riders for Whitefield, and a review of Koramangala's 7 late orders. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
