# <font color='#1d4ed8'>Lecture Script: Advanced Problem Solving with SQL (MySQL)</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Label every member with a segment | Apply CASE WHEN for conditional logic and segmentation | 28 |
| 2 | Compare October's members with November's | Combine result sets with UNION, INTERSECT, and EXCEPT | 32 |
| 3 | Build the list of members who stopped coming | Bring filtering, grouping, joins, and windows together in one workflow | 26 |
| 4 | Answer the full win-back brief | Solve an end-to-end analyst querying task on a real dataset | 22 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 is the longest, because learners meet three new keywords and one error. In Topics 3 and 4, let learners say the next piece of the query before you show it.
> Let learners run every query. The outputs below come from MySQL 8.0.46. `INTERSECT` and `EXCEPT` need MySQL 8.0.31 or later.

---

## <font color='blue'>Scenario</font>

It is 1 December at a Cult.fit-style fitness app. Members book group classes (Yoga, Strength, Dance and Boxing) at centres in Bengaluru, Mumbai and Delhi.

The retention lead has a **win-back** brief for the week:

| Ask | Rule |
|:--|:--|
| Who to target | Members who booked in October but not even once in November |
| What to offer | By October classes: **Regular** (6 or more) a free week, worth ₹500; **Casual** (3 to 5) 30% off, worth ₹300; **Occasional** (1 or 2) one free class, worth ₹150 |
| Who gets a call | The centre manager in each city calls the top 2 by October classes. On a tie, the member who came more recently is called first. |
| What to report | The list, and the total offer cost |

The data has two tables: `members` (30 rows) and `bookings` (120 classes booked in October and November 2026).

> <font color="red">**🎯 Instructor Note**</font> Cult.fit is only the setting. Do not claim it uses this data. The members and `data/fitness_bookings.sql` are invented for teaching.
> Learners load the file once in MySQL 8.0.31 or later and use `fitness_demo`. Treat 1 December 2026 as "today".

---

## <font color='blue'>Problem Statement</font>

The analyst's first draft picked everyone with a booking before 1 November, using `WHERE class_date < '2026-11-01'`. It returned 24 members, and each got the same ₹300 coupon: ₹7,200 in total.

Most of those 24 were still coming in November. They got a "we miss you" message from a gym they had visited that month. Meanwhile, Aarav Mehta, who came 7 times in October and then stopped, got the same small coupon as someone who came once.

> <font color='purple'>**Which members really stopped coming, what should each one be offered, and who should the centre managers call first?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Diya Rao and Kabir Shetty in Bengaluru both came 4 times in October, then stopped. One call slot is left. Who gets the call?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Two new ideas: labelling rows by a rule, and comparing two result lists. Everything else is a tool you already know. Each tool is explained when we first use it.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `CASE WHEN ... THEN ... ELSE ... END` | give each row a label by checking rules from top to bottom |
| 2 | `UNION`, `UNION ALL`, `INTERSECT`, `EXCEPT` | stack, match or subtract two lists of results |
| 3 | `WITH`, `WHERE`, `GROUP BY`, `JOIN`, `RANK() OVER (...)` | chain the tools into one query that builds the target list |
| 4 | `ROW_NUMBER() OVER (...)`, `CASE` inside a calculation | finish the brief: call order and offer cost |

---

## <font color='blue'>How: Walking Through the Win-back Brief</font>

```mermaid
flowchart LR
    A["Topic 1<br>Label members by segment"] --> B["Topic 2<br>Compare the two months"]
    B --> C["Topic 3<br>Build the stopped list"]
    C --> D["Topic 4<br>Calls and offer cost"]
    D --> E["Closing<br>Draft versus final"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Label Every Member with a Segment</font> `28 min`

> <font color='purple'>**The offer depends on how often a member came. How do we turn a count into a label such as "Regular"?**</font>

In Aggregations and GROUP BY you counted rows per group. Here the group is a member, and the count is October classes. The new part is a rule that turns that count into a word.

### <font color='green'>Example: one segment per member</font>

> <font color='purple'>**Which segment does each October member fall into?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: each member with a count and a label. Ask what label a member with exactly 6 classes gets. Answer: Regular.

```sql
SELECT member_id, COUNT(*) AS oct_classes,
       CASE WHEN COUNT(*) >= 6 THEN 'Regular'
            WHEN COUNT(*) >= 3 THEN 'Casual'
            ELSE 'Occasional' END AS segment
FROM bookings
WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
GROUP BY member_id
ORDER BY oct_classes DESC, member_id
LIMIT 8;
```

**Output**

```
+-----------+-------------+---------+
| member_id | oct_classes | segment |
+-----------+-------------+---------+
|       124 |           9 | Regular |
|       101 |           7 | Regular |
|       111 |           6 | Regular |
|       121 |           5 | Casual  |
|       102 |           4 | Casual  |
|       103 |           4 | Casual  |
|       126 |           4 | Casual  |
|       106 |           3 | Casual  |
+-----------+-------------+---------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Counts each member's October classes.
- **Lines 2 to 4** `CASE WHEN` checks the rules from top to bottom and stops at the first one that is true. `ELSE` catches every row that no rule matched. `END AS segment` closes the rule and names the new column.
- **Lines 5 to 7** Keep October rows only, then make one row per member.
- **Lines 8 and 9** Biggest counts first, `member_id` breaks ties, and only the first 8 rows are shown.

> <font color='green'>**Result**</font> Member 111 has exactly 6 classes. The first rule, `>= 6`, is true, so the label is Regular.

### <font color='green'>Extending it: how many members in each segment?</font>

> <font color='purple'>**How big is each segment?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess the biggest segment first. Expected: Occasional, with 12 of the 24 members.

Last time you named an in-between result with a CTE. Here `oct` holds one row per October member.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS oct_classes
             FROM bookings WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
             GROUP BY member_id)
SELECT CASE WHEN oct_classes >= 6 THEN 'Regular'
            WHEN oct_classes >= 3 THEN 'Casual'
            ELSE 'Occasional' END AS segment,
       COUNT(*) AS members
FROM oct
GROUP BY segment
ORDER BY members DESC;
```

**Output**

```
+------------+---------+
| segment    | members |
+------------+---------+
| Occasional |      12 |
| Casual     |       9 |
| Regular    |       3 |
+------------+---------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** The CTE `oct` gives 24 rows, one per member who booked in October.
- **Lines 4 to 6** The same rule as before, now reading the `oct_classes` column.
- **Lines 7 to 10** `GROUP BY segment` groups by the label that `CASE` just made, then counts the members in each.

> <font color='green'>**Result**</font> 3 + 9 + 12 = 24. Every October member got exactly one label.

### <font color='green'>Extending it: the order of the rules matters</font>

> <font color='purple'>**What if the Casual rule is written before the Regular rule?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction. Many learners expect the same counts, because the same rules are there.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS oct_classes
             FROM bookings WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
             GROUP BY member_id)
SELECT CASE WHEN oct_classes >= 3 THEN 'Casual'
            WHEN oct_classes >= 6 THEN 'Regular'
            ELSE 'Occasional' END AS segment,
       COUNT(*) AS members
FROM oct
GROUP BY segment
ORDER BY members DESC;
```

**Output**

```
+------------+---------+
| segment    | members |
+------------+---------+
| Casual     |      12 |
| Occasional |      12 |
+------------+---------+
```

#### <font color='#c2410c'>Logic Explanation</font>

- A member with 9 classes meets `>= 3` first, so `CASE` stops there and says Casual.
- The Regular rule is never reached, so the Regular segment disappears. MySQL gives no error.
- Write the strictest rule first: `>= 6`, then `>= 3`, then `ELSE`.

<p align="center"><img src="images/adv_01_segments.png" alt="Grouped bar chart of 24 October members by segment: with the Regular rule first, Regular 3, Casual 9, Occasional 12; with the Casual rule first, Regular 0, Casual 12, Occasional 12" width="900"></p>

### <font color='green'>Extending it: CASE inside SUM</font>

> <font color='purple'>**How many classes did each city book in October and in November, side by side?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which city dropped the most. Expected: Delhi, from 29 classes to 17, a drop of 12.

```sql
SELECT m.city,
       SUM(CASE WHEN b.class_date < '2026-11-01' THEN 1 ELSE 0 END) AS oct_classes,
       SUM(CASE WHEN b.class_date >= '2026-11-01' THEN 1 ELSE 0 END) AS nov_classes
FROM bookings b
JOIN members m ON m.member_id = b.member_id
GROUP BY m.city
ORDER BY m.city;
```

**Output**

```
+-----------+-------------+-------------+
| city      | oct_classes | nov_classes |
+-----------+-------------+-------------+
| Bengaluru |          23 |          13 |
| Delhi     |          29 |          17 |
| Mumbai    |          21 |          17 |
+-----------+-------------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** For each booking, `CASE` gives 1 if it is in October and 0 if not. `SUM` adds the 1s, so it counts October classes only.
- **Line 3** The same idea for November.
- **Lines 4 to 6** The join from Joins I brings in each member's city, then one row per city.

> <font color='green'>**Result**</font> Classes fell from 73 in October to 47 in November. The data does not yet say which members stopped.

<p align="center"><img src="images/adv_02_city_classes.png" alt="Grouped bar chart of classes booked per city in October and November: Bengaluru 23 and 13, Delhi 29 and 17, Mumbai 21 and 17" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A member booked 6 classes in October. What does `CASE WHEN n >= 3 THEN 'Casual' WHEN n >= 6 THEN 'Regular' ELSE 'Occasional' END` return for this member?

**Options:**
- A) Regular
- B) Casual
- C) Occasional
- D) NULL

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the Regular rule is never checked, because the first rule is already true.
- **B)** Correct: 6 is at least 3, so `CASE` stops at the first rule and returns Casual.
- **C)** Wrong: `ELSE` is used only when no rule is true.
- **D)** Wrong: `NULL` appears only when no rule is true and there is no `ELSE`.

---

## <font color='blue'>Topic 2: Compare October's Members with November's</font> `32 min`

> <font color='purple'>**Topic 1 labelled members. Now we need two lists, October's members and November's. How do we stack, match or subtract them?**</font>

### <font color='green'>Example: everyone active in either month</font>

> <font color='purple'>**How many different members booked at least one class in October or November?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: 28. Common guess: 43, adding October's 24 and November's 19.

```sql
SELECT COUNT(*) AS active_members
FROM (SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
      UNION
      SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30') AS u;
```

**Output**

```
+----------------+
| active_members |
+----------------+
|             28 |
+----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3 and 4** The first list: `member_id` of every October booking.
- **Line 5** `UNION` stacks the second list under the first and removes repeated rows, so each member appears once.
- **Lines 6 and 7** The second list: November bookings. Both lists must have the same number of columns.
- **Lines 1 and 2** Count the rows of the combined list.

> <font color='green'>**Result**</font> 28 of the 30 members booked at least once. Leela Nair and Zoya Mirza never booked.

### <font color='green'>Extending it: UNION ALL keeps every row</font>

> <font color='purple'>**What changes if we write UNION ALL?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number before running. Expected: 120, one row per booking.

```sql
SELECT COUNT(*) AS rows_returned
FROM (SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
      UNION ALL
      SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30') AS u;
```

**Output**

```
+---------------+
| rows_returned |
+---------------+
|           120 |
+---------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `UNION ALL` stacks the two lists and keeps every row, repeats included.
- A member with 7 October classes appears 7 times. So the count is all 120 bookings, not members.

> <font color='green'>**Result**</font> Use `UNION` to count people. Use `UNION ALL` only when every row should be kept, such as stacking two months of bookings.

### <font color='green'>Extending it: members in both months</font>

> <font color='purple'>**How many October members came back in November?**</font>

```sql
SELECT COUNT(*) AS stayed
FROM (SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
      INTERSECT
      SELECT member_id FROM bookings
      WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30') AS s;
```

**Output**

```
+--------+
| stayed |
+--------+
|     15 |
+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `INTERSECT` keeps only the rows found in both lists, each once.

> <font color='green'>**Result**</font> 15 of the 24 October members also came in November. The first draft would have sent all 15 a win-back coupon.

### <font color='green'>Extending it: members who stopped</font>

> <font color='purple'>**Which October members did not book at all in November?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to work out the count from the last two outputs first. Expected: 24 − 15 = 9.

```sql
SELECT member_id FROM bookings
WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
EXCEPT
SELECT member_id FROM bookings
WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30'
ORDER BY member_id;
```

**Output**

```
+-----------+
| member_id |
+-----------+
|       101 |
|       102 |
|       103 |
|       104 |
|       111 |
|       112 |
|       113 |
|       121 |
|       122 |
+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `EXCEPT` takes the first list and removes every row that is also in the second list.
- **Line 6** One `ORDER BY` at the very end sorts the final result.

> <font color='green'>**Result**</font> 9 members stopped coming. This is the target list of the brief.

### <font color='green'>Extending it: swap the two lists</font>

> <font color='purple'>**What does November EXCEPT October give?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask whether the answer is the same 9. Expected: no, a different list of 4 members.

```sql
SELECT member_id FROM bookings
WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30'
EXCEPT
SELECT member_id FROM bookings
WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
ORDER BY member_id;
```

**Output**

```
+-----------+
| member_id |
+-----------+
|       109 |
|       119 |
|       120 |
|       129 |
+-----------+
```

#### <font color='#c2410c'>Logic Explanation</font>

- `UNION` and `INTERSECT` give the same answer in either order. `EXCEPT` does not.
- November `EXCEPT` October gives members who started in November: 4 new members, not the 9 who stopped.

<p align="center"><img src="images/adv_03_member_groups.png" alt="Horizontal bar chart of the 30 members: 15 came both months, 9 stopped coming after October, 4 came only in November, 2 never booked" width="900"></p>

### <font color='green'>Extending it: lists of different widths</font>

> <font color='purple'>**What if the second list also brings the class date?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction. Expected: an error, because the two lists have different numbers of columns.

```sql
SELECT member_id FROM bookings
WHERE class_date BETWEEN '2026-10-01' AND '2026-10-31'
EXCEPT
SELECT member_id, class_date FROM bookings
WHERE class_date BETWEEN '2026-11-01' AND '2026-11-30';
```

**Output**

```
ERROR 1222 (21000) at line 1: The used SELECT statements have a different number of columns
```

#### <font color='#c2410c'>Logic Explanation</font>

- `UNION`, `INTERSECT` and `EXCEPT` compare whole rows. Both lists need the same number of columns, in the same order.
- The fix is to select only `member_id` in both lists.

### <font color='purple'>Quiz 2</font>

**Question:** 24 members booked in October, 19 in November, and 15 booked in both months. How many rows does October's list `UNION` November's list return?

**Options:**
- A) 43
- B) 15
- C) 9
- D) 28

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: 43 = 24 + 19 counts the 15 members of both months twice. Not even `UNION ALL` gives 43 here, because it keeps every booking.
- **B)** Wrong: 15 is what `INTERSECT` returns.
- **C)** Wrong: 9 is October `EXCEPT` November.
- **D)** Correct: `UNION` keeps each member once: 24 + 19 − 15 = 28.

---

## <font color='blue'>Topic 3: Build the List of Members Who Stopped Coming</font> `26 min`

> <font color='purple'>**`EXCEPT` gave us 9 member ids. The managers need names, cities and October classes. How do we get all of that in one query?**</font>

This topic uses tools from earlier sessions together. A CTE names each piece, as in the CTEs session, and a window function ranks rows inside a group, as last session.

### <font color='green'>Example: names, cities and October classes</font>

> <font color='purple'>**Who are the 9 members, and how often did each come in October?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: 9 rows. Ask which CTE gives the counts and which gives the 9 ids.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS oct_classes, MAX(class_date) AS last_class
             FROM bookings WHERE class_date < '2026-11-01' GROUP BY member_id),
lapsed AS (SELECT member_id FROM oct
           EXCEPT
           SELECT member_id FROM bookings WHERE class_date >= '2026-11-01')
SELECT m.name, m.city, o.oct_classes, o.last_class
FROM lapsed l
JOIN oct o ON o.member_id = l.member_id
JOIN members m ON m.member_id = l.member_id
ORDER BY m.city, o.oct_classes DESC, o.last_class DESC;
```

**Output**

```
+-----------------+-----------+-------------+------------+
| name            | city      | oct_classes | last_class |
+-----------------+-----------+-------------+------------+
| Aarav Mehta     | Bengaluru |           7 | 2026-10-18 |
| Diya Rao        | Bengaluru |           4 | 2026-10-27 |
| Kabir Shetty    | Bengaluru |           4 | 2026-10-18 |
| Nisha Gowda     | Bengaluru |           1 | 2026-10-14 |
| Arjun Malhotra  | Delhi     |           5 | 2026-10-29 |
| Kavya Sharma    | Delhi     |           1 | 2026-10-30 |
| Siddharth Joshi | Mumbai    |           6 | 2026-10-29 |
| Pooja Desai     | Mumbai    |           3 | 2026-10-18 |
| Neel Patil      | Mumbai    |           2 | 2026-10-21 |
+-----------------+-----------+-------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Filter and group: one row per October member, with the class count and the last class date. The data starts on 1 October, so `< '2026-11-01'` means October.
- **Lines 3 to 5** The set operation from Topic 2: October members minus anyone with a November booking.
- **Lines 6 to 9** Two joins: `oct` for the counts, `members` for the name and city.
- **Line 10** Sort by city, then most classes, then most recent.

> <font color='green'>**Result**</font> The 9 ids now have names. Each row came from a filter, a group, a set operation and two joins, in one query.

### <font color='green'>Extending it: join the wrong table</font>

> <font color='purple'>**What if we join the 9 ids to `bookings` instead of to the October summary?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask how many rows come back. Many learners say 9.

```sql
WITH lapsed AS (SELECT member_id FROM bookings WHERE class_date < '2026-11-01'
                EXCEPT
                SELECT member_id FROM bookings WHERE class_date >= '2026-11-01')
SELECT COUNT(*) AS result_rows, COUNT(DISTINCT b.member_id) AS members
FROM lapsed l
JOIN bookings b ON b.member_id = l.member_id;
```

**Output**

```
+-------------+---------+
| result_rows | members |
+-------------+---------+
|          33 |       9 |
+-------------+---------+
```

#### <font color='#c2410c'>Logic Explanation</font>

- `bookings` has one row per class, so each member is repeated once per October class: 7 + 4 + 4 + 1 + 5 + 1 + 6 + 3 + 2 = 33.
- This is the row-multiplying join from Joins II. Group first (the `oct` CTE), then join, so that each member is one row.

### <font color='green'>Extending it: rank inside each city</font>

> <font color='purple'>**Who are the top members to call in each city?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask what `RANK` gives Diya and Kabir. Expected: both 2, and Nisha gets 4.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS oct_classes, MAX(class_date) AS last_class
             FROM bookings WHERE class_date < '2026-11-01' GROUP BY member_id),
lapsed AS (SELECT member_id FROM oct EXCEPT SELECT member_id FROM bookings WHERE class_date >= '2026-11-01')
SELECT m.city, m.name, o.oct_classes, o.last_class,
       RANK() OVER (PARTITION BY m.city ORDER BY o.oct_classes DESC) AS city_rank
FROM lapsed l
JOIN oct o ON o.member_id = l.member_id
JOIN members m ON m.member_id = l.member_id
ORDER BY m.city, city_rank, m.name;
```

**Output**

```
+-----------+-----------------+-------------+------------+-----------+
| city      | name            | oct_classes | last_class | city_rank |
+-----------+-----------------+-------------+------------+-----------+
| Bengaluru | Aarav Mehta     |           7 | 2026-10-18 |         1 |
| Bengaluru | Diya Rao        |           4 | 2026-10-27 |         2 |
| Bengaluru | Kabir Shetty    |           4 | 2026-10-18 |         2 |
| Bengaluru | Nisha Gowda     |           1 | 2026-10-14 |         4 |
| Delhi     | Arjun Malhotra  |           5 | 2026-10-29 |         1 |
| Delhi     | Kavya Sharma    |           1 | 2026-10-30 |         2 |
| Mumbai    | Siddharth Joshi |           6 | 2026-10-29 |         1 |
| Mumbai    | Pooja Desai     |           3 | 2026-10-18 |         2 |
| Mumbai    | Neel Patil      |           2 | 2026-10-21 |         3 |
+-----------+-----------------+-------------+------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** The same two CTEs, with `lapsed` on one line.
- **Line 5** `RANK()` numbers the members inside each city by October classes. Equal counts share a rank.
- **Line 9** Sorts by city and rank. `m.name` keeps the order fixed for tied rows.

> <font color='green'>**Result**</font> Bengaluru has two members at rank 2, but only one call slot is left after Aarav. The brief's tie rule is not in this query yet.

### <font color='purple'>Quiz 3</font>

**Question:** Joining the 9 members who stopped to `bookings` returned 33 rows instead of 9. Why?

**Options:**
- A) `bookings` has one row per class, so each member repeats once per October class
- B) `EXCEPT` keeps repeated member ids
- C) The join also brought in November bookings
- D) The `members` table has repeated rows

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the 9 members booked 33 October classes in total, and the join returns one row for each.
- **B)** Wrong: `EXCEPT` returns each member once, as the 9-row output in Topic 2 shows.
- **C)** Wrong: these 9 members have no November bookings at all.
- **D)** Wrong: this query does not read `members`, and `member_id` is its primary key.

---

## <font color='blue'>Topic 4: Answer the Full Win-back Brief</font> `22 min`

> <font color='purple'>**We have the list and a ranking. What is still missing to hand the brief back: the segment, a call order without ties, and the cost?**</font>

### <font color='green'>Example: the final call list</font>

> <font color='purple'>**What is each member's segment, and in what order should each city's manager call?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: Diya is 2 and Kabir is 3 in Bengaluru. Ask which part of `OVER` decides that.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS n, MAX(class_date) AS last_class
             FROM bookings WHERE class_date < '2026-11-01' GROUP BY member_id),
lapsed AS (SELECT member_id FROM oct EXCEPT SELECT member_id FROM bookings WHERE class_date >= '2026-11-01')
SELECT m.city, m.name, o.n AS oct_classes,
       CASE WHEN o.n >= 6 THEN 'Regular' WHEN o.n >= 3 THEN 'Casual' ELSE 'Occasional' END AS segment,
       ROW_NUMBER() OVER (PARTITION BY m.city ORDER BY o.n DESC, o.last_class DESC) AS call_order
FROM lapsed l
JOIN oct o ON o.member_id = l.member_id
JOIN members m ON m.member_id = l.member_id
ORDER BY m.city, call_order;
```

**Output**

```
+-----------+-----------------+-------------+------------+------------+
| city      | name            | oct_classes | segment    | call_order |
+-----------+-----------------+-------------+------------+------------+
| Bengaluru | Aarav Mehta     |           7 | Regular    |          1 |
| Bengaluru | Diya Rao        |           4 | Casual     |          2 |
| Bengaluru | Kabir Shetty    |           4 | Casual     |          3 |
| Bengaluru | Nisha Gowda     |           1 | Occasional |          4 |
| Delhi     | Arjun Malhotra  |           5 | Casual     |          1 |
| Delhi     | Kavya Sharma    |           1 | Occasional |          2 |
| Mumbai    | Siddharth Joshi |           6 | Regular    |          1 |
| Mumbai    | Pooja Desai     |           3 | Casual     |          2 |
| Mumbai    | Neel Patil      |           2 | Occasional |          3 |
+-----------+-----------------+-------------+------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** The same October summary and `EXCEPT` list; the count is now called `n` to keep lines short.
- **Line 5** The Topic 1 rule, written on one line, labels each member.
- **Line 6** `ROW_NUMBER()` never repeats a number. `o.last_class DESC` is the brief's tie rule: the more recent visit comes first.
- **Lines 7 to 10** The same joins, sorted by city and call order.

> <font color='green'>**Result**</font> Six calls: Aarav and Diya in Bengaluru, Arjun and Kavya in Delhi, Siddharth and Pooja in Mumbai. Delhi has only 2 members on the list, so both are called.

<p align="center"><img src="images/adv_04_call_list.png" alt="Horizontal bar chart of October classes for the 9 members who stopped; the top 2 per city are highlighted: Aarav 7 and Diya 4 in Bengaluru, Arjun 5 and Kavya 1 in Delhi, Siddharth 6 and Pooja 3 in Mumbai; Diya beats Kabir on a tie at 4 by the more recent last class" width="900"></p>

### <font color='green'>Extending it: the cost of the offers</font>

> <font color='purple'>**How much will the offers cost, segment by segment?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to estimate from the list above: 2 Regular, 4 Casual, 3 Occasional. Expected total: ₹2,650.

```sql
WITH oct AS (SELECT member_id, COUNT(*) AS n
             FROM bookings WHERE class_date < '2026-11-01' GROUP BY member_id),
lapsed AS (SELECT member_id FROM oct EXCEPT SELECT member_id FROM bookings WHERE class_date >= '2026-11-01'),
seg AS (SELECT CASE WHEN o.n >= 6 THEN 'Regular' WHEN o.n >= 3 THEN 'Casual' ELSE 'Occasional' END AS segment
        FROM lapsed l JOIN oct o ON o.member_id = l.member_id)
SELECT segment, COUNT(*) AS members,
       COUNT(*) * CASE segment WHEN 'Regular' THEN 500 WHEN 'Casual' THEN 300 ELSE 150 END AS offer_cost
FROM seg
GROUP BY segment
ORDER BY offer_cost DESC;
```

**Output**

```
+------------+---------+------------+
| segment    | members | offer_cost |
+------------+---------+------------+
| Casual     |       4 |       1200 |
| Regular    |       2 |       1000 |
| Occasional |       3 |        450 |
+------------+---------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4 and 5** A third CTE, `seg`, gives each of the 9 members a segment.
- **Line 7** A second form of `CASE`: `CASE segment WHEN 'Regular' THEN 500 ...` compares one column with each value in turn. The offer value times the member count gives the cost.
- **Lines 8 to 10** One row per segment, largest cost first.

> <font color='green'>**Result**</font> ₹1,200 + ₹1,000 + ₹450 = ₹2,650 for 9 members.

### <font color='green'>Extending it: the first draft, for comparison</font>

> <font color='purple'>**What did the analyst's first draft pick?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to name the missing piece before running. Expected: the November check, which `EXCEPT` adds.

```sql
SELECT COUNT(DISTINCT b.member_id) AS members, COUNT(DISTINCT b.member_id) * 300 AS coupon_cost
FROM bookings b
JOIN members m ON m.member_id = b.member_id
WHERE b.class_date < '2026-11-01';
```

**Output**

```
+---------+-------------+
| members | coupon_cost |
+---------+-------------+
|      24 |        7200 |
+---------+-------------+
```

#### <font color='#c2410c'>Logic Explanation</font>

- The `WHERE` filter keeps every October booking, but nothing removes members who also came in November.
- So the draft targets all 24 October members. 15 of them were still active, which is the `INTERSECT` count from Topic 2.

### <font color='purple'>Quiz 4</font>

**Question:** Finance lowers the Regular offer from ₹500 to ₹400. The other offers stay the same. What is the new total cost for the 9 members?

**Options:**
- A) ₹2,650
- B) ₹2,250
- C) ₹2,450
- D) ₹3,600

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: ₹2,650 is the old total, before the change.
- **B)** Wrong: this takes ₹400 off the total, but only 2 members save ₹100 each.
- **C)** Correct: 2 × ₹400 + 4 × ₹300 + 3 × ₹150 = ₹800 + ₹1,200 + ₹450 = ₹2,450.
- **D)** Wrong: this gives all 9 members the ₹400 offer and ignores the segments.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**Does the final list add up?**</font>

Every October member either came back in November or did not. So the stayed count and the stopped count must add up to the October count.

```sql
WITH oct AS (SELECT DISTINCT member_id FROM bookings WHERE class_date < '2026-11-01'),
nov AS (SELECT DISTINCT member_id FROM bookings WHERE class_date >= '2026-11-01')
SELECT (SELECT COUNT(*) FROM oct) AS oct_members,
       (SELECT COUNT(*) FROM (SELECT member_id FROM oct INTERSECT SELECT member_id FROM nov) AS s) AS stayed,
       (SELECT COUNT(*) FROM (SELECT member_id FROM oct EXCEPT SELECT member_id FROM nov) AS l) AS lapsed;
```

**Output**

```
+-------------+--------+--------+
| oct_members | stayed | lapsed |
+-------------+--------+--------+
|          24 |     15 |      9 |
+-------------+--------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 and 2** Two CTEs: the October list and the November list.
- **Lines 3 to 5** Three subqueries in one row: all October members, `INTERSECT` for those who stayed, and `EXCEPT` for those who stopped. 15 + 9 = 24.

### <font color='green'>Outcome</font>

| | First draft | Final plan |
|:--|:-:|:-:|
| Rule for "stopped coming" | booked before 1 November | October `EXCEPT` November |
| Members who get an offer | 24 | 9 |
| Active members wrongly targeted | 15 | 0 |
| Offer | the same ₹300 coupon for all | by segment, with `CASE WHEN` |
| Calls to centre managers | none | 6, top 2 per city with `ROW_NUMBER` |
| Total offer cost | ₹7,200 | ₹2,650 |

<p align="center"><img src="images/adv_05_outcome.png" alt="Two bar charts comparing the first draft with the final plan: members who get an offer, 24 versus 9; offer cost, 7,200 rupees versus 2,650 rupees" width="900"></p>

> <font color='green'>**Therefore,**</font> the win-back offer goes to 9 members who really stopped coming. The 2 Regulars get a free week, the 4 Casual members get 30% off, and the 3 Occasional members get a free class, for ₹2,650. The managers call Aarav and Diya in Bengaluru, Arjun and Kavya in Delhi, and Siddharth and Pooja in Mumbai.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: Diya Rao gets the call. Both she and Kabir came 4 times, and Diya's last class was on 27 October, after Kabir's on 18 October.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| CASE WHEN for conditional logic and segmentation | `CASE` checks rules from top to bottom and stops at the first true one, so put the strictest rule first; inside `SUM` it counts rows that match a rule |
| UNION, INTERSECT and EXCEPT | `UNION` stacks lists and removes repeats, `UNION ALL` keeps them, `INTERSECT` keeps rows in both lists, `EXCEPT` subtracts, and its order matters; both lists need the same columns |
| Filtering, grouping, joins and windows in one workflow | Filter and group first, compare lists, then join the summary, not the raw table, and rank with a window |
| End-to-end analyst task | Turn each line of the brief into one named step, then check that the counts add up: 15 + 9 = 24 |
| **Practical value** | One query turns a business brief into a list someone can act on, such as a win-back campaign, a churn report or a call sheet, with the cost known before anything is sent |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
