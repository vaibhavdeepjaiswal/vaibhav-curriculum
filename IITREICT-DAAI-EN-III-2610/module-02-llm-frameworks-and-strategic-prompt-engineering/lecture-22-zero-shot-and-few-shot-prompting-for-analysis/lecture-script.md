# <font color='#1d4ed8'>Lecture Script: Zero-Shot and Few-Shot Prompting for Analysis</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Ask a model to label tickets with no examples | Explain zero-shot and few-shot prompting | 24 |
| 2 | Add solved examples and watch the label change | Use examples in a prompt to steer the model's output with few-shot prompting | 30 |
| 3 | Score five prompts on the same 120 tickets | Choose between zero-shot and few-shot for a task | 28 |
| 4 | Route every ticket and study the ones still wrong | Apply few-shot prompting to a data classification or extraction task | 26 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Today uses a real open model, Qwen2.5-1.5B-Instruct from Hugging Face, so every reply below is an actual model reply, not an example. On a Colab CPU, the download takes about 3 minutes and each call about 5 seconds, so start the first cell before class. Calling it on all 120 tickets with five prompts takes too long for class, so Topic 3 reads the saved replies from `data/model_replies.csv`. The same prompts work in ChatGPT or Claude; a larger model will score higher, but the pattern is what matters.

---

## <font color='blue'>Scenario</font>

TelNet is a Jio-style mobile network. Customer messages come in all day, and each must go to one of four teams:

| Code | Team | Handles |
|:-:|:--|:--|
| BILL | Billing | postpaid bills, charges, bill payments and refunds |
| NET | Network | signal, call quality, coverage, data speed |
| RECH | Recharge | prepaid recharges and plans, **including any problem that starts after a recharge** |
| SIM | SIM desk | SIM cards, eSIM, KYC, porting, activation |

The last rule for RECH is TelNet's own: "data stopped after my recharge" goes to Recharge, not Network, because it is usually a plan-activation fault.

> <font color="red">**🎯 Instructor Note**</font> Jio is only the setting. Don't say it uses this process or data. The 120 tickets in `data/telnet_tickets.csv` are invented for teaching, 30 for each team. The model replies in `data/model_replies.csv` are real outputs of the open model on those invented tickets.

---

## <font color='blue'>Problem Statement</font>

The team asked an LLM to label each message with one of the four codes. It returned a clean code every time, but it sent 22 of the 30 network complaints to the Recharge team.

Someone added 5 solved examples to the prompt. The score went down, from 94 right to 89.

> <font color='purple'>**When do examples in a prompt help, why can they hurt, and how do we pick the prompt that labels our data best?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Adding solved examples to a prompt always makes the model more accurate. True or false?" Options: "True", "False", "Only with 10 or more examples", "Only for English text". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session, we wrote a clear prompt with context, task, format and rules. Today we add examples, and we measure. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `transformers`, a small open chat model, a prompt with `{m}` | ask for a label with no examples |
| 2 | a list of (message, label) pairs joined into the prompt | show the model solved examples |
| 3 | `csv`, `sum()` over saved replies | count right labels for each prompt |
| 4 | label definitions, a list of wrong cases | find what the best prompt still misses |

---

## <font color='blue'>How: From Bare Codes to a Measured Prompt</font>

```mermaid
flowchart LR
    A["Topic 1<br>Zero-shot"] --> B["Topic 2<br>Few-shot"]
    B --> C["Topic 3<br>Score 5 prompts"]
    C --> D["Topic 4<br>Route and review"]
    D --> E["Closing<br>Which prompt ships"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Ask a Model to Label Tickets with No Examples</font> `24 min`

> <font color='purple'>**What does a model do with a task it has been given no examples of?**</font>

- **Zero-shot prompting**: you describe the task and give the input, with **no** solved examples. The model relies on what it learned in training.
- **Few-shot prompting**: you add a **few** solved examples (input → answer) before the new input. The model copies the pattern.

"Shot" means one solved example. One example is "one-shot".

### <font color='green'>Example: load a small open model</font>

> <font color='purple'>**Can we run a chat model ourselves, in Colab?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> This cell downloads about 3 GB the first time. Ask learners what one-word answer they expect.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)
def ask(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=20, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
print(ask("In one word, what colour is a ripe banana?"))
```

**Output**

```
Yellow.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 4** Download an open chat model of 1.5 billion parameters from Hugging Face.
- **Line 6** Wrap our text as a chat message from the user, the same way a chat window does.
- **Line 7** `do_sample=False` makes the model always pick its most likely token, so the same prompt gives the same reply every time.
- **Line 8** Keep only the new tokens, the reply, and turn them back into text.

### <font color='green'>Extending it: a zero-shot label</font>

> <font color='purple'>**With only the four codes, how does the model label two messages?**</font>

```python
head = ("Classify this telecom support message into one of these labels: BILL, NET, RECH, SIM.\n"
        "Reply with only the label.\n\n")
zero = head + "Message: {m}\nLabel:"
for m in ["Calls keep dropping after a few seconds.",
          "I was charged twice on my postpaid bill this month."]:
    print(ask(zero.format(m=m)), "|", m)
```

**Output**

```
RECH | Calls keep dropping after a few seconds.
BILL | I was charged twice on my postpaid bill this month.
```

#### <font color='#c2410c'>Logic Explanation</font>

- BILL is obvious from the words "bill" and "charged".
- "RECH" for dropped calls is wrong. The model has only four short codes to go on, and nothing tells it what RECH covers. It guessed.
- The format is perfect: one clean code. Zero-shot was good at **format** but weak at **our meaning** of the codes.

### <font color='purple'>Quiz 1</font>

**Question:** A prompt holds these solved examples before the new message. What does this print, and what kind of prompt is it?

```python
pairs = [("A", "BILL"), ("B", "NET"), ("C", "NET")]
print(len(pairs), [l for m, l in pairs].count("NET"))
```

**Options:**
- A) 3 1, a zero-shot prompt
- B) 3 2, a few-shot prompt
- C) 2 3, a few-shot prompt
- D) 3 2, a zero-shot prompt

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: two of the labels are NET, and solved examples make it few-shot.
- **B)** Correct: 3 examples, 2 of them NET. A prompt with solved examples is few-shot (here, three-shot).
- **C)** Wrong: `len(pairs)` is 3, printed first.
- **D)** Wrong: the count is right, but a prompt with examples is not zero-shot.

---

## <font color='blue'>Topic 2: Add Solved Examples and Watch the Label Change</font> `30 min`

> <font color='purple'>**Can a few solved examples teach the model what our codes mean?**</font>

Good examples are **balanced** (each label appears about equally), **varied** (different wording), and include the **tricky rule** you care about, such as "problem after a recharge → RECH".

### <font color='green'>Example: eight balanced examples</font>

> <font color='purple'>**With 2 examples per label, what does the model say about dropped calls now?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what `few8.count("Label:")` will be. Many say 8. It is 9, because the new message ends with an empty "Label:".

```python
examples = [("Bill amount is wrong, I am on the 399 plan.", "BILL"), ("Signal is weak on the top floor.", "NET"),
            ("Need a duplicate SIM, mine is damaged.", "SIM"), ("Internet not working since my recharge this morning.", "RECH"),
            ("I want my bill split into two payments.", "BILL"), ("My number was ported but I get no service.", "SIM"),
            ("Video calls freeze in the market area.", "NET"), ("Paid for a 249 recharge, got no data pack.", "RECH")]
def shots(pairs):
    return "".join(f"Message: {m}\nLabel: {l}\n\n" for m, l in pairs)
few8 = head + shots(examples) + "Message: {m}\nLabel:"
print(few8.count("Label:"), "labels in the prompt")
print(ask(few8.format(m="Calls keep dropping after a few seconds.")))
```

**Output**

```
9 labels in the prompt
NET
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 4** A list of (message, label) pairs: 2 per code, in mixed order.
- **Lines 5 and 6** `shots()` turns each pair into a "Message / Label" block and joins them into one string.
- **Line 7** Instruction, then the 8 solved examples, then the new message with an empty label for the model to fill.
- **Line 9** With examples, dropped calls go to NET, the right team.

### <font color='green'>Extending it: what the model actually reads</font>

> <font color='purple'>**What does the end of the few-shot prompt look like?**</font>

```python
print(few8[-160:])
```

**Output**

```
ce.
Label: SIM

Message: Video calls freeze in the market area.
Label: NET

Message: Paid for a 249 recharge, got no data pack.
Label: RECH

Message: {m}
Label:
```

#### <font color='#c2410c'>Logic Explanation</font>

- The prompt is a repeating pattern. The model's most likely next token after the final "Label:" is a label in the same style.
- That is why few-shot steers **format** and **meaning** at once: the model copies both.
- `{m}` is still a placeholder here; `.format(m=...)` fills it for each ticket.

### <font color='purple'>Quiz 2</font>

**Question:** Which set of 4 examples is best for teaching the four codes?

**Options:**
- A) 4 recharge messages, all labelled RECH
- B) 4 messages, all saying "data not working", each with a different label
- C) One clear message for each of BILL, NET, RECH and SIM
- D) 4 billing messages copied from the test tickets

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: one label only, so the model learns to say RECH for everything.
- **B)** Wrong: the same text with four labels teaches a contradiction.
- **C)** Correct: balanced, one per label, each clearly showing its meaning.
- **D)** Wrong: one label only, and copying test tickets makes the score look better than it really is.

---

## <font color='blue'>Topic 3: Score Five Prompts on the Same 120 Tickets</font> `28 min`

> <font color='purple'>**One message proves nothing. Which prompt is best across all 120?**</font>

The mentor ran five prompts on all 120 tickets with the same model and saved every reply:

| Column | Prompt |
|:--|:--|
| `zero_codes` | zero-shot, the four bare codes |
| `few_5` | 5 examples: 1 BILL, 1 NET, 2 RECH, 1 SIM |
| `few_8` | the 8 balanced examples from Topic 2 |
| `zero_defined` | zero-shot, with a one-line definition of each code |
| `defined_plus_8` | the definitions **and** the 8 examples |

### <font color='green'>Example: count the right labels</font>

> <font color='purple'>**Which prompt gets the most exact labels?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to rank the five before running. Most expect "definitions + 8 examples" to win, because it has the most help.

```python
import csv
rows = list(csv.DictReader(open("model_replies.csv", encoding="utf-8")))
labels = ["BILL", "NET", "RECH", "SIM"]
for col in ["zero_codes", "few_5", "few_8", "zero_defined", "defined_plus_8"]:
    right = sum(r[col] == r["label"] for r in rows)
    clean = sum(r[col] in labels for r in rows)
    print(f"{col:<15} {right:>3} right  {clean:>3} clean replies")
```

**Output**

```
zero_codes       94 right  120 clean replies
few_5            89 right  120 clean replies
few_8           102 right  120 clean replies
zero_defined    113 right  120 clean replies
defined_plus_8   78 right   78 clean replies
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** A reply counts as right only if it **exactly** equals the true label, because a routing program needs the exact code.
- **Line 6** A "clean" reply is one of the four codes and nothing else.

<p align="center"><img src="images/zf_01_score_by_prompt.png" alt="Bar chart of exact right labels out of 120 for five prompts: bare codes 94, five unbalanced examples 89, eight balanced examples 102, labels defined 113, definitions plus eight examples 78" width="900"></p>

### <font color='green'>Extending it: right labels per team</font>

> <font color='purple'>**Where does each prompt win and lose?**</font>

```python
for col in ["zero_codes", "few_8", "zero_defined"]:
    per = {}
    for lab in labels:
        per[lab] = sum(r[col] == lab == r["label"] for r in rows)
    print(f"{col:<13}", per)
```

**Output**

```
zero_codes    {'BILL': 30, 'NET': 8, 'RECH': 30, 'SIM': 26}
few_8         {'BILL': 30, 'NET': 30, 'RECH': 12, 'SIM': 30}
zero_defined  {'BILL': 30, 'NET': 27, 'RECH': 30, 'SIM': 26}
```

#### <font color='#c2410c'>Logic Explanation</font>

- Bare codes: NET is right only 8 times out of 30. The model doesn't know what "NET" and "RECH" mean to TelNet.
- 8 examples: NET is now perfect, but RECH falls to 12 of 30. Recharge messages full of "Rs" and "deducted" look like the billing examples, so the model sends them to BILL.
- Definitions: the rule is written in words, so both NET and RECH are mostly right.

<p align="center"><img src="images/zf_02_by_label.png" alt="Grouped bar chart of right labels per team for three prompts: bare codes get NET 8 of 30; eight examples get NET 30 but RECH only 12; definitions get BILL 30, NET 27, RECH 30 and SIM 26" width="900"></p>

### <font color='green'>Extending it: why more help scored lowest</font>

> <font color='purple'>**What went wrong with definitions plus examples?**</font>

```python
odd = [r["defined_plus_8"] for r in rows if r["defined_plus_8"] not in labels]
print(len(odd), sorted(set(odd)))
```

**Output**

```
42 ['KYC', 'LABEL: BILL', 'LABEL: NET', 'LABEL: RECH', 'Label: NET']
```

#### <font color='#c2410c'>Logic Explanation</font>

- 42 replies broke the format: "LABEL: RECH" instead of "RECH", or a word from the definitions, "KYC". Many of them name the right team, but a program matching exact codes rejects them all.
- A longer prompt is not automatically a better prompt. Every change must be **measured** on labelled data.

| Choose | When |
|:--|:--|
| **Zero-shot** | The task is common, or you can write the rule clearly in words. Cheaper and shorter. |
| **Few-shot** | The rule is hard to put in words, the codes are your own, or you need an exact output style. |
| **Both** | Only after testing; check the format as well as the meaning. |

### <font color='purple'>Quiz 3</font>

**Question:** You need to label reviews as "positive" or "negative", words every model already understands. Which do you try first?

**Options:**
- A) Few-shot with 20 examples
- B) Zero-shot, then test it on labelled reviews
- C) Few-shot with only positive examples
- D) No prompt; read every review yourself

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: 20 examples cost tokens and may not be needed for such a common task.
- **B)** Correct: the labels are common words. Start simple, measure, and add examples only if the score is low.
- **C)** Wrong: one-sided examples push the model towards "positive".
- **D)** Wrong: that ignores the tool. Read a sample to check it, not every review.

---

## <font color='blue'>Topic 4: Route Every Ticket and Study the Ones Still Wrong</font> `26 min`

> <font color='purple'>**The best prompt gets 113 of 120. What are the other 7?**</font>

### <font color='green'>Example: the definitions prompt, live</font>

> <font color='purple'>**Does the definitions prompt fix dropped calls? What about a KYC message?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask where "outgoing calls are blocked" pulls the model. Expected: towards calls or recharge, even though KYC is a SIM desk issue.

```python
defs = ("Classify this telecom support message into one of these labels:\n"
        "BILL = postpaid bills, charges shown on a bill, bill payments and refunds\n"
        "NET = signal, call quality, coverage and data speed\n"
        "RECH = prepaid recharges and plans, including any problem that starts after a recharge\n"
        "SIM = SIM cards, eSIM, KYC, porting and activation\n"
        "Reply with only the label.\n\nMessage: {m}\nLabel:")
for m in ["Calls keep dropping after a few seconds.", "My KYC is pending and outgoing calls are blocked."]:
    print(ask(defs.format(m=m)), "|", m)
```

**Output**

```
NET | Calls keep dropping after a few seconds.
RECH | My KYC is pending and outgoing calls are blocked.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 5** One line per code, in plain words, including TelNet's own recharge rule.
- **Line 8** Dropped calls are now NET. The KYC message still goes to RECH, even though KYC is listed under SIM.

### <font color='green'>Extending it: list every ticket still wrong</font>

> <font color='purple'>**Are the 7 errors random, or the same mistake repeated?**</font>

```python
msgs = {r["ticket_id"]: r["message"] for r in csv.DictReader(open("telnet_tickets.csv", encoding="utf-8"))}
wrong = [(r["label"], r["zero_defined"], msgs[r["ticket_id"]]) for r in rows if r["zero_defined"] != r["label"]]
print(len(wrong), "wrong")
for w in sorted(set(wrong)):
    print(w)
```

**Output**

```
7 wrong
('NET', 'BILL', 'WiFi calling does not connect on my phone.')
('SIM', 'RECH', 'My KYC is pending and outgoing calls are blocked.')
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** A dictionary from ticket id to message, so we can show the text of each wrong reply.
- **Line 2** Keep (true label, model label, message) for every wrong reply.
- **Line 4** `set()` removes repeats. All 7 errors are just 2 messages: WiFi calling appears 3 times and KYC 4 times.

#### <font color='#c2410c'>Logic Explanation</font>

- This is where few-shot earns its place: add **one example for each pattern the definitions miss**, such as a KYC message labelled SIM, then score all 120 again.
- Use new wording for those examples, never the test tickets themselves, or the score will look better than the model really is.
- The same steps work for **extraction**, such as pulling the rupee amount out of each recharge message: write the rule, add examples for the hard cases, and measure.

### <font color='purple'>Quiz 4</font>

**Question:** The 8-example prompt got 102 of 120 right. What percentage is that?

```python
right, total = 102, 120
print(round(right / total * 100, 1))
```

**Options:**
- A) 1.2
- B) 0.85
- C) 102.0
- D) 85.0

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: that is 120 ÷ 102, the wrong way round.
- **B)** Wrong: that is the fraction before multiplying by 100.
- **C)** Wrong: that is the count, not a percentage.
- **D)** Correct: 102 ÷ 120 × 100 = 85.0.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Which prompt should TelNet route its tickets with?**</font>

### <font color='green'>Outcome</font>

| Prompt | Right of 120 | Clean replies | Network tickets right | Recharge tickets right |
|:--|:-:|:-:|:-:|:-:|
| Zero-shot, bare codes | 94 | 120 | 8 of 30 | 30 of 30 |
| Few-shot, 5 unbalanced | 89 | 120 | 30 of 30 | 7 of 30 |
| Few-shot, 8 balanced | 102 | 120 | 30 of 30 | 12 of 30 |
| **Zero-shot, labels defined** | **113** | **120** | **27 of 30** | **30 of 30** |
| Definitions + 8 examples | 78 | 78 | | |

> <font color='green'>**Therefore,**</font> the first prompt failed because the bare codes NET and RECH meant nothing to the model, so it guessed. Examples taught it what NET means but tilted recharge messages towards BILL, and the 5 unbalanced examples did worse than none. Writing each code's meaning in one line scored 113 of 120, and the 7 misses were just 2 messages, which are now clear targets for 2 well-chosen examples.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "False". Here, 5 examples lowered the score from 94 to 89, and definitions plus examples fell to 78 exact labels.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Zero-shot and few-shot | Zero-shot gives the task with no solved examples; few-shot adds a few input → answer pairs that the model copies. |
| Steering with examples | Examples set both the meaning and the format of the reply. Keep them balanced, varied, and focused on the tricky rules. |
| Choosing between them | Start zero-shot when the rule can be written in words; add examples when it can't, or for patterns the rule misses. Always measure on labelled data. |
| Applying few-shot to classification | Score every prompt on the same labelled set, look at the wrong cases, and add examples that target those patterns. |
| **Practical value** | Same model, same tickets: the prompt alone moved the score from 78 to 113. Measuring before shipping kept 22 network complaints from reaching the wrong team. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
