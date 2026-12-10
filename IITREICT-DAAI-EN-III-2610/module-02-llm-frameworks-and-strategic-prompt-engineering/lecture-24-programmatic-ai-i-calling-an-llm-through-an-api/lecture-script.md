# <font color='#1d4ed8'>Lecture Script: Programmatic AI I: Calling an LLM through an API</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | See what a request and a response look like | Explain what an API is, in plain terms | 22 |
| 2 | Write the call to Claude, and read what comes back | Make a simple API call to an LLM such as OpenAI or Claude from Python | 32 |
| 3 | Wrap the call in a function that returns a clean label | Pass a prompt and read the response in code | 30 |
| 4 | Label all 120 reviews in one loop | Recognise when an API beats a chat interface | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> The Claude call in Topic 2 needs an API key, which is billed per token. If you have one, store it in Colab's **Secrets** panel as `ANTHROPIC_API_KEY` and run it live. If not, run everything else: the response-reading code uses a saved **example response**, and Topics 3 and 4 use the open model Qwen2.5-1.5B-Instruct as a free, local stand-in with the same function shape. Every output in this script comes from a real run, except the Claude reply, which is marked as an example.

---

## <font color='blue'>Scenario</font>

SoundKart is a boAt-style brand of earphones and smartwatches. Every week, its product team reads customer reviews and labels each one **positive**, **negative** or **mixed** (praises one thing, complains about another). The labels feed a weekly quality report.

| review_id | product | review | label |
|:--|:--|:--|:--|
| RV8001 | Rockerz 450 | Bluetooth keeps disconnecting every few minutes. | negative |
| RV8002 | Airdopes 141 | Good sound, but the battery drains fast. | mixed |

> <font color="red">**🎯 Instructor Note**</font> boAt is only the setting. Don't say it uses this process or data. The 120 reviews in `data/soundkart_reviews.csv` are invented for teaching; the `label` column is the team's own label, used to check the model.

---

## <font color='blue'>Problem Statement</font>

The team has been labelling reviews by pasting them into a chat window, 20 at a time, then copying each label back into a spreadsheet by hand. For 120 reviews that is 6 pastes and 120 copied labels, every week, with no record of exactly what was asked.

The team lead wants the labels to land in a file automatically, with the same prompt every week.

> <font color='purple'>**How does a Python program send a prompt to an LLM, read the answer, and do it for every row?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which job suits an API better than a chat window?" Options: "Asking one question about a concept", "Labelling 5,000 reviews every week", "Brainstorming a slide title", "Asking for a one-off explanation of an error". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already know dictionaries, functions, loops and JSON. An API call is all four together. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | a request body as a dictionary, `json.dumps()` | what we send |
| 2 | the `anthropic` library, `client.messages.create()`, the response object | send it and get a reply |
| 3 | a function `label_review(text, llm)` | prompt in, clean label out |
| 4 | a `for` loop over the CSV | the same call for every row |

---

## <font color='blue'>How: From One Call to 120</font>

```mermaid
flowchart LR
    A["Topic 1<br>Request and response"] --> B["Topic 2<br>Call and read"]
    B --> C["Topic 3<br>A labelling function"]
    C --> D["Topic 4<br>Loop over 120 rows"]
    D --> E["Closing<br>Chat or API?"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: See What a Request and a Response Look Like</font> `22 min`

> <font color='purple'>**When code "talks to" an LLM, what actually travels between them?**</font>

An **API** (Application Programming Interface) is a fixed way for one program to ask another for something. Your program sends a **request** in an agreed format; the other side sends back a **response** in an agreed format. A chat window is a person-friendly screen on top of the same API.

| Part | In plain terms | For an LLM API |
|:--|:--|:--|
| Endpoint | the address you send to | the provider's "messages" address |
| API key | your secret pass, which identifies who pays | a long string, kept out of your code |
| Request body | what you ask for | model name, maximum reply length, the messages |
| Response | what comes back | the reply text, why it stopped, tokens used |

### <font color='green'>Example: a request body is just a dictionary</font>

> <font color='purple'>**What do we send to ask for one review label?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what type `body["messages"]` is. Answer: a list, because a conversation can hold many messages.

```python
import json
review = "Good sound, but the battery drains fast."
body = {"model": "claude-opus-5-5",
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": f"Label this review as positive, negative or mixed: {review}"}]}
print(json.dumps(body, indent=1)[:200])
print(type(body["messages"]).__name__, len(body["messages"]))
```

**Output**

```
{
 "model": "claude-opus-5-5",
 "max_tokens": 1024,
 "messages": [
  {
   "role": "user",
   "content": "Label this review as positive, negative or mixed: Good sound, but the battery drains fast."
  }
list 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `model` names which LLM to use. `claude-opus-5-5` is Anthropic's Claude Opus 5.5.
- **Line 4** `max_tokens` caps the length of the reply, in tokens.
- **Line 5** `messages` is a list of turns. Each has a `role` (`user` for us) and `content` (the prompt).
- **Line 6** `json.dumps()` shows the dictionary as JSON text, which is what actually travels to the API.

### <font color='purple'>Quiz 1</font>

**Question:** Why should an API key never be written directly into a notebook you share?

**Options:**
- A) It makes the code run slower
- B) Anyone with the key can make calls that are billed to you
- C) The API rejects keys written in code
- D) Keys only work inside a chat window

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: where the key is stored doesn't change speed.
- **B)** Correct: the key identifies who pays. Keep it in Colab Secrets or an environment variable, never in the code.
- **C)** Wrong: the API accepts the key however your code supplies it. The risk is that others can read it.
- **D)** Wrong: keys are for programs; chat windows use your login.

---

## <font color='blue'>Topic 2: Write the Call to Claude, and Read What Comes Back</font> `32 min`

> <font color='purple'>**What does the actual Python call look like, and what object comes back?**</font>

The provider's Python library builds the request, sends it and turns the response into an object. For Claude, the library is `anthropic`.

### <font color='green'>Example: the call</font>

> <font color='purple'>**How few lines does a real LLM call need?**</font>

```python
# Run once in Colab:  !pip install anthropic
import os, anthropic
from google.colab import userdata
os.environ["ANTHROPIC_API_KEY"] = userdata.get("ANTHROPIC_API_KEY")
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Label this review as positive, negative or mixed. Reply with only the label: Good sound, but the battery drains fast."}],
)
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** Read the key from Colab Secrets, so it never appears in the notebook.
- **Line 4** `anthropic.Anthropic()` creates a **client**. It finds the key in the `ANTHROPIC_API_KEY` environment variable by itself.
- **Lines 5 to 9** `client.messages.create(...)` sends the same three fields as our dictionary in Topic 1, and waits for the reply.
- Without a key, this cell stops with a credentials error naming where the library looked for one. That error is the library telling you it has no pass, not a bug in your code.

> <font color="red">**🎯 Instructor Note**</font> Other providers follow the same shape: a client, a create call with a model name and a list of messages, and a response object. Only the library name and the field names differ, so check that provider's quick-start page.

### <font color='green'>Extending it: read the response object</font>

> <font color='purple'>**What is inside `response`?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> This uses a saved example response, `data/example_response.json`, loaded into the library's own `Message` type, so it runs without a key. Ask: "How many blocks will the content have, one or two?"

```python
import json, anthropic
response = anthropic.types.Message.model_validate(json.load(open("example_response.json", encoding="utf-8")))
print(type(response).__name__, response.stop_reason)
print([block.type for block in response.content])
print(response.usage.input_tokens, "tokens in,", response.usage.output_tokens, "tokens out")
```

**Output**

```
Message end_turn
['thinking', 'text']
61 tokens in, 38 tokens out
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `Message.model_validate(...)` builds the same object `client.messages.create()` returns, from saved JSON.
- **Line 3** `stop_reason` says why the reply ended: `end_turn` means it finished normally. `max_tokens` would mean it was cut off.
- **Line 4** `content` is a **list of blocks**. Claude Opus 5.5 thinks before answering, so a `thinking` block comes first and the answer is in the `text` block.
- **Line 5** `usage` reports tokens in and out, which is what you are billed for.

### <font color='green'>Extending it: the common mistake</font>

> <font color='purple'>**Many tutorials read the answer with `response.content[0].text`. What happens here?**</font>

```python
print(response.content[0].text)
```

**Output** (last line of the error)

```
AttributeError: 'ThinkingBlock' object has no attribute 'text'
```

A safe way that works whatever the block order:

```python
reply = "".join(block.text for block in response.content if block.type == "text")
print(repr(reply))
```

**Output**

```
'mixed'
```

#### <font color='#c2410c'>Code Explanation</font>

- Position 0 is the thinking block, which has no `.text`. Never assume the answer is at a fixed position.
- **Line 1** Keep only the `text` blocks and join their text. `repr()` shows the quotes, so we can see there are no stray spaces.

### <font color='purple'>Quiz 2</font>

**Question:** A response's blocks are shown as plain dictionaries. What does this print?

```python
blocks = [{"type": "thinking"}, {"type": "text", "text": "positive"}]
print([b["text"] for b in blocks if b["type"] == "text"][0])
```

**Options:**
- A) An error, because the first block has no "text"
- B) thinking
- C) positive
- D) ['positive']

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the `if` skips the thinking block before `b["text"]` is read.
- **B)** Wrong: that is a block type, not the answer.
- **C)** Correct: only the text block is kept, and `[0]` takes its text.
- **D)** Wrong: `[0]` takes the item out of the list.

---

## <font color='blue'>Topic 3: Wrap the Call in a Function That Returns a Clean Label</font> `30 min`

> <font color='purple'>**How do we pass a prompt in, and get back something a program can store?**</font>

A **function** keeps the prompt in one place and checks the reply before returning it. We pass the LLM in as an argument, so the same function works with Claude or with a free local model.

### <font color='green'>Example: a free local model as the LLM</font>

> <font color='purple'>**Can we test the function without paying for API calls?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> This downloads about 3 GB the first time; start it before class.

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
def local_llm(prompt):
    enc = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt", return_dict=True)
    out = model.generate(**enc, max_new_tokens=10, do_sample=False)
    return tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
print(local_llm("Reply with one word: is fire hot or cold?"))
```

**Output**

```
Hot
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `local_llm(prompt)` takes a prompt string and returns the reply string: the same shape as a Claude call wrapped in a function.
- With a key, the Claude version of `local_llm` is the Topic 2 call plus the safe text reading, returning `reply`.

### <font color='green'>Extending it: the labelling function</font>

> <font color='purple'>**How do we make sure every reply is one of our three labels?**</font>

```python
PROMPT = ("Label the sentiment of this product review as positive, negative or mixed.\n"
          "mixed = the review praises one thing and complains about another.\n"
          "Reply with only the label.\n\nReview: {r}")
def label_review(text, llm):
    reply = llm(PROMPT.format(r=text)).strip().lower()
    return reply if reply in ("positive", "negative", "mixed") else "CHECK: " + reply
for r in ["Battery lasts two full days, totally worth the price.", "Good sound, but the battery drains fast."]:
    print(label_review(r, local_llm), "|", r)
```

**Output**

```
positive | Battery lasts two full days, totally worth the price.
mixed | Good sound, but the battery drains fast.
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** One fixed prompt with a `{r}` placeholder and a one-line definition of "mixed".
- **Line 5** Pass the filled prompt to whichever LLM was given, then tidy the reply.
- **Line 6** If the reply is not one of the three labels, return it marked "CHECK:" so a person can look, instead of storing a broken label.

### <font color='purple'>Quiz 3</font>

**Question:** The model replies "Positive." with a capital and a full stop. What does `label_review` return?

**Options:**
- A) positive
- B) Positive.
- C) CHECK: positive.
- D) mixed

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `.lower()` handles the capital, but the full stop stays, so "positive." is not in the allowed list.
- **B)** Wrong: `.strip().lower()` has already changed it to "positive.".
- **C)** Correct: "positive." fails the check and is returned marked for review. Adding `.strip(".")` would fix this case.
- **D)** Wrong: the function never changes the label itself.

---

## <font color='blue'>Topic 4: Label All 120 Reviews in One Loop</font> `24 min`

> <font color='purple'>**What does the API give us that the chat window couldn't?**</font>

### <font color='green'>Example: the first 4 rows, live</font>

> <font color='purple'>**Does the function agree with the team's labels?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Each call takes about 3 seconds on a Colab CPU. Run only these 4 live; the full 120 took 394 seconds and were saved.

```python
import csv
rows = list(csv.DictReader(open("soundkart_reviews.csv", encoding="utf-8")))
for r in rows[:4]:
    print(r["review_id"], label_review(r["review"], local_llm), "| true:", r["label"])
```

**Output**

```
RV8001 negative | true: negative
RV8002 mixed | true: mixed
RV8003 positive | true: positive
RV8004 positive | true: positive
```

### <font color='green'>Extending it: score the saved run of all 120</font>

> <font color='purple'>**How many of the 120 labels match, and where are the misses?**</font>

```python
saved = {r["review_id"]: r["model_label"] for r in csv.DictReader(open("model_labels.csv", encoding="utf-8"))}
right = sum(saved[r["review_id"]] == r["label"] for r in rows)
print(len(saved), "labelled;", right, "match the team's labels")
for lab in ["positive", "negative", "mixed"]:
    sel = [r for r in rows if r["label"] == lab]
    print(f"{lab:<9} {sum(saved[r['review_id']] == lab for r in sel)} of {len(sel)}")
```

**Output**

```
120 labelled; 116 match the team's labels
positive  50 of 50
negative  40 of 40
mixed     26 of 30
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The saved labels, as a dictionary from review id to label, written by the same loop over all 120 rows.
- **Line 2** Compare each saved label with the team's label.
- All 4 misses are the same review, "Comfortable fit, though the mic is weak on calls.", labelled positive. One clear example of it in the prompt would be the next fix.

<p align="center"><img src="images/api_01_labels.png" alt="Bar chart of model labels matching the team's labels: positive 50 of 50, negative 40 of 40, mixed 26 of 30" width="900"></p>

| Use a **chat window** when | Use an **API** when |
|:--|:--|
| You ask one question, once | The same prompt runs on many rows |
| You want to explore and follow up | The task repeats every day or week |
| The answer goes to you, a person | The answer goes into a file, a database or another program |
| No code is involved | You need a record of the exact prompt and every reply |

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
labels = ["mixed", "positive", "mixed", "negative"]
print(labels.count("mixed") / len(labels) * 100)
```

**Options:**
- A) 2
- B) 0.5
- C) 25.0
- D) 50.0

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: 2 is the count before dividing.
- **B)** Wrong: 0.5 is the fraction before multiplying by 100.
- **C)** Wrong: that would be one "mixed" out of 4.
- **D)** Correct: 2 of 4 is 0.5, and × 100 gives 50.0.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Should the weekly labelling move from the chat window to the API?**</font>

### <font color='green'>Outcome</font>

| | Chat window | API loop |
|:--|:--|:--|
| Steps for 120 reviews | 6 pastes, 120 labels copied by hand | one loop |
| Prompt | retyped or pasted each time | fixed in `PROMPT` |
| Where the labels go | typed into a sheet | written straight to `model_labels.csv` |
| Odd replies | spotted by eye, if at all | marked "CHECK:" by the code |
| Result in this run (local model) | | 116 of 120 match; 394 seconds on a CPU |

> <font color='green'>**Therefore,**</font> the chat window was the wrong tool because the task is the same prompt on many rows, every week. An API call inside a function, inside a loop, labelled all 120 reviews with one fixed prompt and wrote them to a file. 116 matched the team's labels, and the 4 misses were one review text, which is now a clear target for the prompt.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Labelling 5,000 reviews every week" is the API job. The other three are one-off questions that suit a chat window.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| What an API is | A fixed request-and-response format between programs: an endpoint, a key, a request body, a response. |
| Making an API call | Install the library, keep the key in Secrets, create a client, call `messages.create()` with a model, a token limit and messages. |
| Passing a prompt and reading the response | Read `stop_reason` and `usage`, and take the text from the `text` blocks, never from `content[0]` blindly. Wrap it in a function that checks the reply. |
| When an API beats a chat window | Repeated prompts, many rows, results that go into files or programs, and a need for a record. |
| **Practical value** | A weekly job of 6 pastes and 120 hand-copied labels became one loop that writes the labels to a file. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
