# <font color='#1d4ed8'>Lecture Script: MasterClass: Inside a Large Language Model</font>

---

## <font color='blue'>Agenda</font>

This 90-minute masterclass has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Watch a real model guess the next word | Explain at a high level how an LLM is built and what its architecture involves | 22 |
| 2 | Split reviews into tokens and count them | Describe what tokenization is and how a model turns text into tokens | 24 |
| 3 | Compare closed and open models on one Hindi review | Distinguish proprietary from open-source model ecosystems and the trade-offs | 18 |
| 4 | Find, download and read an open tokenizer | Recognise where tools like Hugging Face fit in the open-source landscape | 14 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> This is a concepts session with live demos, not a coding drill. Run every cell yourself in Colab and keep learners on the "why". The first run of Topic 1 downloads GPT-2 (about 500 MB), so start that cell before class. If `tiktoken` is missing in Colab, run `!pip install tiktoken` first.
> All outputs below come from a real run. Model outputs can differ slightly with other library versions.

---

## <font color='blue'>Scenario</font>

GlowKart is a Nykaa-style beauty store. Every evening, its customer team sends the day's reviews to an LLM in one request and asks for a summary of complaints. Reviews come in three styles:

| Style | Example |
|:--|:--|
| English | Delivery was late by three days and the box was damaged. |
| Hinglish (Hindi in Roman letters) | Delivery teen din late aayi aur box toota hua tha. |
| Hindi (Devanagari script) | डिलीवरी तीन दिन देर से आई और डिब्बा टूटा हुआ था। |

The batching tool keeps adding reviews to the request until it reaches **2,000 tokens**, then stops.

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting. Don't say it uses this tool or this data. The 120 reviews in `data/glowkart_reviews.csv` and the 2,000-token limit are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The team sized the batch with a rule of thumb: "1 word is about 1.3 tokens". The day's 120 reviews had 1,274 words, so the estimate was 1,656 tokens, well under 2,000.

But the summary kept missing complaints. When the team counted tokens with the model's own tokenizer, the batch was 3,143 tokens. Only the first 74 reviews fitted, so 46 reviews never reached the model.

> <font color='purple'>**What is a token, why does the same sentence cost different numbers of tokens, and what is the model doing with them?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A 5-word Hindi sentence and a 5-word English sentence. Which uses more tokens?" Options: "English", "Hindi", "The same", "It depends on the model". Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You have used lists, dictionaries and strings in Python. Today's tools are libraries that load real models. Each is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | a dictionary of next words, `transformers` with GPT-2 | an LLM predicts the next token from the ones before it |
| 2 | `tiktoken`, `.encode()`, `.decode()` | turn text into token ids and back |
| 3 | four tokenizers, two closed and two open | different models cut the same text differently |
| 4 | Hugging Face `AutoTokenizer.from_pretrained()` | download an open model's parts by name |

---

## <font color='blue'>How: Opening Up the Model</font>

```mermaid
flowchart LR
    A["Topic 1<br>Next-token prediction"] --> B["Topic 2<br>Tokens"]
    B --> C["Topic 3<br>Closed vs open"]
    C --> D["Topic 4<br>Hugging Face"]
    D --> E["Closing<br>Fixing the batch"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Watch a Real Model Guess the Next Word</font> `22 min`

> <font color='purple'>**When ChatGPT writes a reply, what is it actually doing at each moment?**</font>

At its core, a **large language model** does one job: given some text, it predicts the next piece of text. It repeats that job, one piece at a time, to write a full reply.

### <font color='green'>Example: a tiny next-word counter</font>

> <font color='purple'>**From three short reviews, what word usually comes after "arrived"?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to read the corpus and guess the list for "arrived" before running. Expected: late, on, late.

```python
corpus = "the parcel arrived late . the parcel arrived on time . the refund arrived late ."
words = corpus.split()
after = {}
for i in range(len(words) - 1):
    after.setdefault(words[i], []).append(words[i + 1])
print(after["arrived"])
print(after["the"])
print(after["arrived"].count("late") / len(after["arrived"]))
```

**Output**

```
['late', 'on', 'late']
['parcel', 'parcel', 'refund']
0.6666666666666666
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** For every word, store the word that came right after it. `.setdefault(key, [])` creates an empty list the first time it sees a key.
- **Line 8** "late" follows "arrived" 2 times out of 3, so its chance is about 0.67.
- This counter only looks one word back. A real LLM looks back over thousands of tokens and learns the pattern instead of counting it.

### <font color='green'>Extending it: a real model, GPT-2</font>

> <font color='purple'>**What does an actual LLM predict after "The parcel arrived two days"?**</font>

GPT-2 is a small, free, open model from 2019. It is built the same way as today's large chat models.

```python
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")
ids = tok("The parcel arrived two days", return_tensors="pt").input_ids
probs = model(ids).logits[0, -1].softmax(-1)
top = probs.topk(5)
for p, i in zip(top.values, top.indices):
    print(repr(tok.decode(i)), round(p.item(), 3))
```

**Output**

```
' after' 0.381
' before' 0.2
' later' 0.198
' ago' 0.063
' late' 0.044
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** Download GPT-2's tokenizer and its trained model by name.
- **Line 5** Turn the sentence into token ids, the numbers the model reads.
- **Line 6** The model gives a score to every token it knows. `softmax` turns the scores into chances that add up to 1.
- **Lines 7 to 9** The 5 most likely next tokens. " after" wins with 38%. Note the space at the start: the space is part of the token.

### <font color='green'>Extending it: write by repeating the guess</font>

> <font color='purple'>**If we keep adding the top guess, what sentence comes out? And how big is this model?**</font>

```python
out = model.generate(ids, max_new_tokens=8, do_sample=False)
print(tok.decode(out[0]))
n = sum(p.numel() for p in model.parameters())
print(f"{n:,} parameters")
```

**Output**

```
The parcel arrived two days after the first.

"I
124,439,808 parameters
```

#### <font color='#c2410c'>Logic Explanation</font>

- `generate` predicts a token, adds it to the text, and predicts again, 8 times. That loop is how every chat model writes.
- The text is fluent but not about anything real. The model only continues patterns; it has no record of any actual parcel.
- **Parameters** are the numbers learned during training. GPT-2 has about 124 million. Today's chat models have many billions.

### <font color='green'>How an LLM is built</font>

```mermaid
flowchart LR
    T["Text"] --> K["Tokenizer<br>text to token ids"]
    K --> E["Embeddings<br>each id becomes a list of numbers"]
    E --> X["Transformer layers<br>attention: each token looks at the others"]
    X --> P["Output<br>a chance for every possible next token"]
    style K fill:#dcfce7,stroke:#16a34a
    style X fill:#fef3c7,stroke:#d97706
```

| Stage of building | What happens | Result |
|:--|:--|:--|
| Pre-training | Predict the next token on a huge pile of web pages, books and code | A model that continues any text |
| Instruction tuning | Train on examples of questions and good answers | A model that follows requests |
| Feedback tuning | People rate answers, and the model learns their preferences | A helpful, safer chat assistant |

> <font color="red">**🎯 Instructor Note**</font> Keep this at the picture level. The one idea to land: **attention** lets every token look at every earlier token, so "it" in a sentence can be linked to the right noun. Don't go into the maths.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
after = {"arrived": ["late", "on", "late", "late"]}
print(after["arrived"].count("late") / len(after["arrived"]))
```

**Options:**
- A) 3
- B) 0.25
- C) 0.75
- D) 4

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: 3 is the count alone, before dividing.
- **B)** Wrong: 0.25 is the chance of "on".
- **C)** Correct: "late" appears 3 times out of 4, so its chance is 0.75.
- **D)** Wrong: 4 is the length of the list.

---

## <font color='blue'>Topic 2: Split Reviews into Tokens and Count Them</font> `24 min`

> <font color='purple'>**The model reads tokens, not words. What exactly is a token?**</font>

A **token** is a piece of text the model treats as one unit: a whole common word, part of a rare word, a space plus a word, or a punctuation mark. **Tokenization** is cutting text into tokens and giving each one an id number from a fixed **vocabulary**.

### <font color='green'>Example: one English review</font>

> <font color='purple'>**How many tokens does a 6-word review use?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess the token count. Most say 6, one per word. The answer is 9.

```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
review = "Refund still not received. Very disappointed."
ids = enc.encode(review)
print(ids)
print([enc.decode([i]) for i in ids])
print(len(review.split()), "words,", len(ids), "tokens")
```

**Output**

```
[4032, 1263, 2103, 539, 4036, 13, 15668, 25406, 13]
['Ref', 'und', ' still', ' not', ' received', '.', ' Very', ' disappointed', '.']
6 words, 9 tokens
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `cl100k_base` is the tokenizer used by the GPT-4 and GPT-3.5 family of models.
- **Line 4** `.encode()` turns text into a list of token ids.
- **Line 6** Decoding one id at a time shows the pieces. "Refund" is split in two, and each full stop is its own token.

### <font color='green'>Extending it: the same review in three styles</font>

> <font color='purple'>**Does the language of a review change its token count?**</font>

```python
same = {"English": "Delivery was late by three days and the box was damaged.",
        "Hinglish": "Delivery teen din late aayi aur box toota hua tha.",
        "Hindi": "डिलीवरी तीन दिन देर से आई और डिब्बा टूटा हुआ था।"}
for lang, text in same.items():
    print(f"{lang:<9} {len(text.split()):>2} words {len(enc.encode(text)):>3} tokens")
```

**Output**

```
English   11 words  12 tokens
Hinglish  10 words  15 tokens
Hindi     11 words  53 tokens
```

#### <font color='#c2410c'>Logic Explanation</font>

- The three sentences say the same thing. The Hindi one costs more than 4 times the tokens of the English one.
- A tokenizer learns its pieces from its training text. If that text was mostly English, English words get whole-word tokens and Hindi words get cut into tiny pieces.

### <font color='green'>Extending it: inside one Hindi word</font>

> <font color='purple'>**What pieces does "डिब्बा" (box) become?**</font>

```python
print([enc.decode([i]) for i in enc.encode("डिब्बा")])
```

**Output**

```
['�', '�', 'ि�', '�', '्�', '�', 'ा']
```

#### <font color='#c2410c'>Logic Explanation</font>

- One Hindi word becomes 7 tokens. The � marks show pieces smaller than a single letter: the tokenizer works on the raw bytes of the text, and each Hindi letter takes 3 bytes.
- That is why the rule of thumb "1 word ≈ 1.3 tokens" holds for English but breaks for Hindi.

### <font color='purple'>Quiz 2</font>

**Question:** A learner wants to know how many tokens "Box toota hua tha" uses, and runs this. What does it print?

```python
print(len("Box toota hua tha".split()))
```

**Options:**
- A) 4, and that is the token count
- B) 17
- C) 1
- D) 4, but that is the word count, not the token count

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `.split()` counts words. Only the model's tokenizer counts tokens.
- **B)** Wrong: 17 is the number of characters, which this code does not count.
- **C)** Wrong: the list has 4 items.
- **D)** Correct: 4 words. The token count needs `enc.encode()`, and for Hinglish it is usually higher.

---

## <font color='blue'>Topic 3: Compare Closed and Open Models on One Hindi Review</font> `18 min`

> <font color='purple'>**Do all models cut the same sentence the same way?**</font>

Models come from two broad ecosystems:

| | Proprietary (closed) | Open-source (open weights) |
|:--|:--|:--|
| Examples | GPT models from OpenAI, Claude from Anthropic, Gemini from Google | Llama, Mistral, Gemma, GPT-2, BERT |
| How you use it | Send text to the company's servers through an app or API | Download the model and run it on your own machine or cloud |
| Cost | Pay per token | Free model, but you pay for the computers |
| Quality | Usually the strongest for general tasks | Smaller ones are weaker; the best open models are close behind |
| Data privacy | Your text leaves your company | Your text can stay inside |
| Control | The company can change or retire the model | You keep the exact version and can fine-tune it |

### <font color='green'>Example: four tokenizers, one sentence</font>

> <font color='purple'>**How many tokens does each model need for our Hindi review?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask which will be lowest. Hint: `o200k_base` is the newer OpenAI tokenizer, and `bert-base-multilingual-cased` was trained on Wikipedia in 104 languages.

```python
import tiktoken
from transformers import AutoTokenizer
text = "डिलीवरी तीन दिन देर से आई और डिब्बा टूटा हुआ था।"
for name in ["cl100k_base", "o200k_base"]:
    print(f"{name:<29} {len(tiktoken.get_encoding(name).encode(text)):>3} tokens")
for name in ["gpt2", "bert-base-multilingual-cased"]:
    print(f"{name:<29} {len(AutoTokenizer.from_pretrained(name).tokenize(text)):>3} tokens")
```

**Output**

```
cl100k_base                    53 tokens
o200k_base                     18 tokens
gpt2                           73 tokens
bert-base-multilingual-cased   22 tokens
```

#### <font color='#c2410c'>Logic Explanation</font>

- The first two are tokenizers of closed models; the last two belong to open models.
- The newer closed tokenizer, `o200k_base`, uses 18 tokens against 53 for the older one. The open multilingual BERT uses 22, while the open, English-only GPT-2 uses 73.
- The split depends on the tokenizer's training text, not on whether the model is open or closed.

### <font color='green'>Extending it: vocabulary size</font>

> <font color='purple'>**How many different tokens does each tokenizer know?**</font>

```python
print(tiktoken.get_encoding("cl100k_base").n_vocab, tiktoken.get_encoding("o200k_base").n_vocab)
print(AutoTokenizer.from_pretrained("gpt2").vocab_size, AutoTokenizer.from_pretrained("bert-base-multilingual-cased").vocab_size)
```

**Output**

```
100277 200019
50257 119547
```

#### <font color='#c2410c'>Logic Explanation</font>

- A bigger vocabulary has room for whole pieces of more languages, so it needs fewer tokens per sentence. `o200k_base` has about twice the vocabulary of `cl100k_base`.
- Fewer tokens means a lower bill with a closed model, and more text fitting into one request with any model.

### <font color='purple'>Quiz 3</font>

**Question:** GlowKart's legal team says customer reviews must not leave the company's own servers. Which option fits?

**Options:**
- A) Send the reviews to a proprietary model's API
- B) Run an open-source model on the company's own servers
- C) Count the tokens first, then send to any API
- D) Translate the reviews to English, then send them to an API

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: with an API, the text goes to the provider's servers.
- **B)** Correct: an open model can be downloaded and run in-house, so the reviews never leave.
- **C)** Wrong: counting tokens does not change where the text goes.
- **D)** Wrong: the translated reviews still leave the company.

---

## <font color='blue'>Topic 4: Find, Download and Read an Open Tokenizer</font> `14 min`

> <font color='purple'>**Where did `"gpt2"` and `"bert-base-multilingual-cased"` come from?**</font>

**Hugging Face** is the main home of open-source AI. It has three parts:

| Part | What it is | What we used it for today |
|:--|:--|:--|
| The Hub (huggingface.co) | A shared library of models and datasets, each with a page called a **model card** | The names "gpt2" and "bert-base-multilingual-cased" |
| `transformers` | A Python library that downloads a model by name and runs it | `AutoTokenizer`, `AutoModelForCausalLM` |
| `tokenizers` and `datasets` | Libraries for fast tokenizing and for loading data | Used behind the scenes |

### <font color='green'>Example: look inside the multilingual tokenizer</font>

> <font color='purple'>**How does the open BERT tokenizer split Hindi and Hinglish?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask what the `##` might mean. Answer: "this piece continues the word before it".

```python
from transformers import AutoTokenizer
mbert = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
print(mbert.tokenize("डिब्बा टूटा हुआ था।"))
print(mbert.tokenize("Box toota hua tha."))
```

**Output**

```
['ड', '##ि', '##ब', '##्', '##बा', 'ट', '##ूट', '##ा', 'हुआ', 'था', '।']
['Box', 'too', '##ta', 'hu', '##a', 'tha', '.']
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `from_pretrained(name)` downloads the files listed on the model's Hub page, once, and caches them.
- **Line 3** Common Hindi words such as "हुआ" and "था" are whole tokens. Rarer ones are split into letter pieces.
- **Line 4** Hinglish is cut like unusual English: "toota" becomes "too" + "##ta".

#### <font color='#c2410c'>Logic Explanation</font>

Before you pick an open model from the Hub, read its model card for:

- **Languages** it was trained on: the cause of the token counts we saw.
- **Licence**: some open models limit commercial use.
- **Size**: larger models need a GPU to run.

### <font color='purple'>Quiz 4</font>

**Question:** In `['Box', 'too', '##ta', 'hu', '##a', 'tha', '.']`, how many words of the original sentence were split into more than one token?

**Options:**
- A) 3
- B) 0
- C) 2
- D) 7

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: "tha" and "Box" are single tokens. Only the pieces with `##` mark a split.
- **B)** Wrong: the `##` pieces show that two words were split.
- **C)** Correct: "toota" became "too" + "##ta", and "hua" became "hu" + "##a".
- **D)** Wrong: 7 is the number of tokens, not of split words.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What happens when we count the whole day's batch with real tokenizers?**</font>

```python
import csv
import tiktoken
rows = list(csv.DictReader(open("glowkart_reviews.csv", encoding="utf-8")))
words = sum(len(r["text"].split()) for r in rows)
print(len(rows), "reviews,", words, "words, rule-of-thumb", round(words * 1.3), "tokens")
for name in ["cl100k_base", "o200k_base"]:
    enc = tiktoken.get_encoding(name)
    print(name, sum(len(enc.encode(r["text"])) for r in rows), "tokens")
```

**Output**

```
120 reviews, 1274 words, rule-of-thumb 1656 tokens
cl100k_base 3143 tokens
o200k_base 1814 tokens
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `csv.DictReader` reads the file as one dictionary per review, with the column names as keys.
- **Lines 4 and 8** Count words for the estimate, and real tokens with each tokenizer.

And split by language:

```python
enc = tiktoken.get_encoding("cl100k_base")
for lang in ["en", "hinglish", "hi"]:
    sel = [r for r in rows if r["language"] == lang]
    w = sum(len(r["text"].split()) for r in sel)
    t = sum(len(enc.encode(r["text"])) for r in sel)
    print(f"{lang:<9} {len(sel):>3} reviews {w:>4} words {t:>5} tokens {t / w:.2f} per word")
```

**Output**

```
en         54 reviews  574 words   712 tokens 1.24 per word
hinglish   33 reviews  346 words   556 tokens 1.61 per word
hi         33 reviews  354 words  1875 tokens 5.30 per word
```

<p align="center"><img src="images/ll_01_tokens_per_word.png" alt="Grouped bar chart of tokens per word by review language: the 1.3 rule of thumb fits English (1.24 and 1.21), is a little low for Hinglish (1.61 and 1.49), and is far too low for Hindi with cl100k_base (5.30) though close with o200k_base (1.70)" width="900"></p>

### <font color='green'>Outcome</font>

| | Estimate: words × 1.3 | Counted with `cl100k_base` | Counted with `o200k_base` |
|:--|:-:|:-:|:-:|
| Tokens for 120 reviews | 1,656 | 3,143 | 1,814 |
| Hindi share of the tokens | 28% | 60% | 33% |
| Reviews that fit the 2,000-token batch | 120 (in theory) | 74 | 120 |
| Reviews the summary never saw | 0 (in theory) | 46 | 0 |

<p align="center"><img src="images/ll_02_batch_tokens.png" alt="Stacked bar chart of total tokens for 120 reviews split by language, against a 2,000-token limit: the estimate is 1,656, cl100k_base counts 3,143 with Hindi alone 1,875, and o200k_base counts 1,814" width="900"></p>

> <font color='green'>**Therefore,**</font> the batch broke because a word-based rule of thumb was used for a token limit, and the older tokenizer cuts Hindi into 5.30 tokens per word. Counting with the model's own tokenizer before sending shows the real size. Moving to a model with a tokenizer that handles Hindi well fits all 120 reviews in 1,814 tokens.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "It depends on the model" is the best answer. Hindi usually needs more tokens, but by 53 to 12 with `cl100k_base` and only 18 to 12 with `o200k_base`.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| How an LLM is built | It predicts the next token, again and again. Text goes through a tokenizer, embeddings and transformer layers with attention. It is pre-trained on huge text, then tuned to follow instructions. |
| Tokenization | Text is cut into tokens from a fixed vocabulary, each with an id. Count tokens with the model's own tokenizer; words × 1.3 only holds for English. |
| Proprietary vs open-source | Closed models are strong and easy but cost per token and send data out. Open models can run in-house and stay fixed, but you run the computers. |
| Hugging Face | The Hub hosts open models with model cards, and `transformers` downloads them by name. Check languages, licence and size first. |
| **Practical value** | Token counts decide cost, speed and what fits in one request. Checking them before sending put all 120 reviews, not 74, into the complaint summary. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
