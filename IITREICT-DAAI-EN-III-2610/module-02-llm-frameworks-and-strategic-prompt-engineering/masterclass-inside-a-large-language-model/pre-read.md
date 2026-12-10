## <span style="color:#2F7DDE">MasterClass: Inside a Large Language Model</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>MasterClass: Inside a Large Language Model"]
  Q["<b>The Big Question</b><br/><i>How does a model read text and guess the next word?</i>"]
  CV["<b>Course use case</b><br/>Analysts check how many tokens 120 customer reviews use before sending them"]
  RL["<b>Real-world example</b><br/>A phone keyboard suggesting the next word in a chat message"]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered how your phone knows you will type "soon" after "see you"?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Recall**</span> the word that most often follows "see you" in your own chats.
- <span style="color:#D9660B">**Explain**</span> how counting past messages lets a keyboard guess the next word.
- <span style="color:#D9660B">**Demonstrate**</span> how one long word can split into smaller pieces.
- <span style="color:#D9660B">**Compare**</span> a keyboard app you pay for with a free one anyone can change.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> large language models, next-word prediction, tokens, tokenization, proprietary and open-source models, and Hugging Face.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Rohan types "see you" to his friend Arjun. His phone keyboard shows three choices: "soon", "tomorrow" and "there". He taps "soon". The keyboard learned these choices from messages he typed before.

A <span style="color:#D9660B">**large language model**</span> means a program trained on huge amounts of text to predict the next piece of text.

In your course, you will check how a model splits customer reviews before sending them.

> <span style="color:#2F7DDE">**Think about it:**</span> Why would "soon" come first for Rohan but "there" for his sister?

---

### <span style="color:#2F7DDE">The Next-Word Puzzle</span>

Here are Rohan's last 10 messages that started with "see you".

| Next word Rohan typed | Times |
|:---------------------:|:-----:|
| soon | 5 |
| tomorrow | 3 |
| there | 2 |

<span style="color:#D9660B">**What you want to happen:**</span>

- The keyboard shows the word Rohan typed most often first.
- The keyboard learns again when Rohan's habits change.
- A long or rare word still gets a sensible guess.

Here is how it might start. You do not need to understand it yet.

```python
counts = {"soon": 5, "tomorrow": 3, "there": 2}
print(max(counts, key=counts.get))
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What chance, out of 10, does the keyboard give to "soon"?
> - What should the keyboard do with a word it has never seen?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Out of 10, what chance should the keyboard give to "tomorrow"?**
Hint: Divide the times by the total.

**2. How could the keyboard handle the new word "unbelievable"?**
Hint: Look for smaller pieces such as "un", "believ" and "able".

**3. Why might a Hindi message need more pieces than an English one?**
Hint: Think about which language the keyboard saw more of while learning.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How does a model turn text into pieces and guess what comes next?**</span>
>
> And does every model cut the same sentence into the same pieces?
