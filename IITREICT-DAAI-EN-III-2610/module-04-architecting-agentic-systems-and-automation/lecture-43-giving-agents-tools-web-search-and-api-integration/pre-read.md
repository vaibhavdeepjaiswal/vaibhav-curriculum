## <span style="color:#2F7DDE">Academic Session 43: Giving Agents Tools: Web, Search, and API Integration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Academic Session 43: Giving Agents Tools: Web, Search, and API Integration"]
  Q["<b>The Big Question</b><br/><i>How does an AI fetch today's facts, and what can go wrong?</i>"]
  CV["<b>Course use case</b><br/>A travel assistant that checks live weather, articles and exchange rates"]
  RL["<b>Real-world example</b><br/>A pilgrim group's organiser checking train and weather updates by phone"]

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

Have you ever been told the weather for a different town with the same name?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how an AI agent gets facts from outside services.
- <span style="color:#D9660B">**Apply**</span> live search, weather and currency tools in an agent.
- <span style="color:#D9660B">**Compare**</span> an agent's answer with the facts its tool returned.
- <span style="color:#D9660B">**Identify**</span> the points where fetching outside facts can fail.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> APIs, web search, tool wrappers, timeouts, ambiguous names, and hidden instructions in web text.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Mr. Iyer from Madurai organises a group trip to Shirdi for 30 people. Before leaving, Mr. Iyer checks the train status, the weather and a temple timing page. One website shows the weather for a different Shirdi road. Another page has an old timing. A call to the temple office confirms the timing before telling the group.

An <span style="color:#D9660B">**API**</span> means a web address that returns data for a program to read, such as a forecast.

In your course, you will connect an assistant to live services and test where it slips.

> <span style="color:#2F7DDE">**Think about it:**</span> How would Mr. Iyer know a web page was out of date?

---

### <span style="color:#2F7DDE">The Trip Check Puzzle</span>

Here is what Mr. Iyer found before the trip.

| Check | Source | What it said | Trustworthy? |
|:----|:----|:----|:-----:|
| Train status | Railway app | On time | Yes |
| Weather | Weather site | 31°C, matched to a nearby village | Unsure |
| Temple timing | Old blog post | Opens 5 am | Unsure |
| Temple timing | Temple office phone | Opens 4 am | Yes |

<span style="color:#D9660B">**What you want to happen:**</span>

- Get each fact from a source made for it.
- Notice when a source matched the wrong place.
- Confirm facts that two sources disagree on.

Here is how it might start. You do not need to understand it yet.

```python
checks = {"train": "app", "weather": "site", "timing": "blog"}
print([k for k, src in checks.items() if src == "blog"])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What if the weather site was slow to load?
> - What if the blog asked readers to do something strange?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which two checks gave different answers?**
Hint: Look at the temple timing rows.

**2. Which source would you trust for the temple timing, and why?**
Hint: Think about who keeps it up to date.

**3. What would you tell the group if the weather site did not load?**
Hint: Think about saying what you do not know.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can an agent use live services and still give answers you can trust?**</span>
>
> And what should it do when a service fails or misleads?
