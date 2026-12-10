# <font color='#1d4ed8'>Lecture Script: Aggregating and Combining: groupby, merge, and reshape</font>

---

## <font color='blue'>Agenda</font>

The lecture has four topics, and each one ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Total and average orders by city and by month | Group and aggregate data with groupby | 26 |
| 2 | Add each product's category from a second table, and see what an inner join drops | Combine DataFrames with merge, mirroring SQL joins | 32 |
| 3 | Lay revenue out as a grid, and turn a wide target sheet into rows | Reshape data with pivot_table or melt | 26 |
| 4 | Build the category-vs-target report | Summarise a dataset by category for reporting | 24 |
| — | Closing: Outcome & Summary | | 12 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Learners know SQL `GROUP BY` and `JOIN` from Module 1, and pandas selection, filtering and cleaning. This session maps those SQL ideas onto pandas. Outputs are from pandas 3.0; on pandas 2.x the numbers are the same.

---

## <font color='blue'>Scenario</font>

GlowCart is a Nykaa-style beauty store selling online in four cities. Its category team keeps three files: an order export, a product list, and a monthly target sheet from finance.

| order_id | month | city | product_id | qty | amount_rs |
|:--|:--|:--|:--|:-:|:-:|
| GC30001 | 2026-10 | Bengaluru | P202 | 1 | 449 |

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting. Don't say it uses this process or data. The 120 orders, 13 products and 4 target rows in `data/` are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The quarterly review dashboard showed December revenue down by a third from November, and Skincare only just on target. The category head is preparing to cut the Skincare launch budget. The dashboard was built by joining orders to the product list.

> <font color='purple'>**What do the three files really say about each category against its target?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "You join 120 orders to a product list. How many rows can the result have?" Options: "Always 120", "120 or fewer", "120 or more", "Any number". Give learners 30 seconds to respond in chat. Reveal the answer in Topic 2.

---

## <font color='blue'>What We Will Use</font>

You already know DataFrames, filtering, `.value_counts()` and SQL `GROUP BY` and `JOIN`. Each new tool is explained when we first use it.

| Topic | Tools | SQL idea |
|:-:|:--|:--|
| 1 | `.groupby()`, `.agg()` | `GROUP BY` with `SUM`, `COUNT`, `AVG` |
| 2 | `.merge(how=...)`, `indicator=`, `pd.concat()` | `INNER JOIN`, `LEFT JOIN` |
| 3 | `.pivot_table()`, `.melt()` | a cross-tab, and its reverse |
| 4 | groupby, merge and pivot together | a reporting query |

---

## <font color='blue'>How: From Three Files to One Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>Group and total"] --> B["Topic 2<br>Join the tables"]
    B --> C["Topic 3<br>Pivot and melt"]
    C --> D["Topic 4<br>Target report"]
    D --> E["Closing<br>Category review"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Total and Average Orders by City and by Month</font> `26 min`

> <font color='purple'>**How do 120 rows become one number per city?**</font>

### <font color='green'>Example: load the three files</font>

```python
import pandas as pd
pd.set_option("display.width", 120); pd.set_option("display.max_columns", 10)
orders = pd.read_csv("glowcart_orders.csv")
products = pd.read_csv("glowcart_products.csv")
targets = pd.read_csv("glowcart_targets.csv")
print(orders.shape, products.shape, targets.shape)
print(orders.head(3))
```

**Output**

```
(120, 6) (13, 4) (4, 4)
  order_id    month       city product_id  qty  amount_rs
0  GC30001  2026-10  Bengaluru       P202    1        449
1  GC30002  2026-10  Bengaluru       P203    1        799
2  GC30003  2026-10  Bengaluru       P104    3       1197
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 6** 120 orders, 13 products and 4 target rows (one per category).
- Orders hold a `product_id` but no category; the category lives in the product list.

### <font color='green'>Extending it: one group, one total</font>

**Predict before running: What will happen?**

```python
print(orders.groupby("city")["amount_rs"].sum().sort_values(ascending=False))
```

**Output**

```
city
Mumbai       39697
Bengaluru    35745
Delhi        32600
Kolkata      16263
Name: amount_rs, dtype: int64
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.groupby("city")` puts rows with the same city together; `["amount_rs"].sum()` totals each group. It is `SELECT city, SUM(amount_rs) ... GROUP BY city` in SQL.
- The result is a Series with the cities as its index.

### <font color='green'>Extending it: several summaries at once</font>

```python
monthly = orders.groupby("month").agg(orders=("order_id", "count"),
                                      revenue=("amount_rs", "sum"),
                                      avg_order=("amount_rs", "mean")).round(0)
print(monthly)
```

**Output**

```
         orders  revenue  avg_order
month                              
2026-10      40    40983     1025.0
2026-11      40    44536     1113.0
2026-12      40    38786      970.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 3** `.agg()` takes `new_name=(column, function)` pairs, so one call gives a count, a sum and a mean per month.
- December revenue is ₹38,786, 13% below November. The dashboard said a third. Keep that difference in mind.

### <font color='purple'>Quiz 1</font>

**Question:** What does this print?

```python
t = pd.DataFrame({"c": ["A", "B", "A", "B", "A"], "v": [10, 20, 30, 40, 50]})
print(t.groupby("c")["v"].mean().tolist())
```

**Options:**
- A) [90, 60]
- B) [30.0]
- C) [10.0, 20.0]
- D) [30.0, 30.0]

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: those are sums, not means.
- **B)** Wrong: there are two groups, so two values.
- **C)** Wrong: those are only the first values of each group.
- **D)** Correct: A is (10 + 30 + 50) / 3 = 30, and B is (20 + 40) / 2 = 30.

---

## <font color='blue'>Topic 2: Add Each Product's Category from a Second Table, and See What an Inner Join Drops</font> `32 min`

> <font color='purple'>**Where did a third of December go?**</font>

### <font color='green'>Example: the dashboard's join</font>

**Predict before running: What will happen?**

```python
print(products.head(3))
inner = orders.merge(products, on="product_id")
print(len(orders), "orders ->", len(inner), "rows after merge")
print(inner.groupby("month")["amount_rs"].sum().to_dict())
```

**Output**

```
  product_id            product category  mrp_rs
0       P101     Matte Lipstick   Makeup     499
1       P102       Kajal Pencil   Makeup     249
2       P103  Liquid Foundation   Makeup     899
120 orders -> 113 rows after merge
{'2026-10': 40983, '2026-11': 44536, '2026-12': 29799}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `.merge(on="product_id")` matches rows with the same product ID and adds the product columns. By default it is an **inner** join, like SQL `INNER JOIN`: only rows found in both tables are kept.
- **Line 3** 7 orders vanished without any warning.
- **Line 4** December falls to ₹29,799, a third below November. This is the dashboard's number.

### <font color='green'>Extending it: a left join shows what is missing</font>

```python
left = orders.merge(products, on="product_id", how="left", indicator=True)
print(left["_merge"].value_counts().to_dict())
lost = left[left["_merge"] == "left_only"]
print(lost["product_id"].value_counts().to_dict(), "| months:", lost["month"].unique().tolist(), "| Rs", lost["amount_rs"].sum())
```

**Output**

```
{'both': 113, 'left_only': 7, 'right_only': 0}
{'P205': 5, 'P206': 2} | months: ['2026-12'] | Rs 8987
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `how="left"` keeps every order, like SQL `LEFT JOIN`; unmatched orders get blanks for the product columns. `indicator=True` adds a `_merge` column saying where each row was found.
- **Line 4** Two product IDs, P205 and P206, are not in the product list. All 7 orders are from December and are worth ₹8,987.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: "Any number". An inner join can drop rows; if the right table had a repeated product ID, a join could also add rows. That is why we check row counts after every merge.

### <font color='green'>Extending it: complete the product list, then join safely</font>

> <font color='purple'>**What are P205 and P206?**</font>

The catalogue team confirms that they are two skincare products launched in December.

```python
new_items = pd.DataFrame({"product_id": ["P205", "P206"], "product": ["Retinol Serum", "Lip Balm SPF"],
                          "category": ["Skincare", "Skincare"], "mrp_rs": [999, 199]})
catalogue = pd.concat([products, new_items], ignore_index=True)
full = orders.merge(catalogue, on="product_id", how="left", validate="many_to_one")
print(len(full), "rows |", full["category"].isna().sum(), "without a category")
```

**Output**

```
120 rows | 0 without a category
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `pd.concat()` stacks DataFrames with the same columns on top of each other: 13 + 2 products.
- **Line 4** `validate="many_to_one"` makes pandas raise an error if a product ID appears twice in the catalogue, which would duplicate orders.
- **Line 5** Two checks after the merge: still 120 rows, and every order has a category.

| pandas | SQL | Keeps |
|:--|:--|:--|
| `how="inner"` (default) | `INNER JOIN` | rows found in both tables |
| `how="left"` | `LEFT JOIN` | every row of the left table |
| `how="outer"` | `FULL OUTER JOIN` | every row of both tables |

### <font color='purple'>Quiz 2</font>

**Question:** What does this print?

```python
a = pd.DataFrame({"k": [1, 2, 3]}); b = pd.DataFrame({"k": [1, 3, 4], "x": ["p", "q", "r"]})
print(len(a.merge(b, on="k")), len(a.merge(b, on="k", how="left")), len(a.merge(b, on="k", how="outer")))
```

**Options:**
- A) 2 3 4
- B) 3 3 3
- C) 2 3 3
- D) 2 2 4

**Correct Answer:** A

**Explanation:**
- **A)** Correct: keys 1 and 3 match (2 rows); left keeps all of `a` (3); outer keeps 1, 2, 3 and 4 (4).
- **B)** Wrong: an inner join drops key 2, which has no match.
- **C)** Wrong: an outer join also keeps key 4 from `b`.
- **D)** Wrong: a left join keeps key 2 with a blank `x`.

---

## <font color='blue'>Topic 3: Lay Revenue Out as a Grid, and Turn a Wide Target Sheet into Rows</font> `26 min`

> <font color='purple'>**How do we see every category in every month at once?**</font>

### <font color='green'>Example: `pivot_table`</font>

**Predict before running: What will happen?**

```python
grid = full.pivot_table(index="category", columns="month", values="amount_rs", aggfunc="sum")
print(grid)
```

**Output**

```
month      2026-10  2026-11  2026-12
category                            
Fragrance    13387    24674    13185
Haircare      4291     3743     1048
Makeup       12525     6885     4288
Skincare     10780     9234    20265
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `.pivot_table()` groups by two columns and spreads one of them across: categories as rows, months as columns, each cell the sum of `amount_rs`.
- Skincare nearly doubled in December once the new products are counted. Makeup and Haircare fell steadily.

### <font color='green'>Extending it: `melt`, the reverse</font>

> <font color='purple'>**Finance's target sheet is a grid. How do we join it to our data?**</font>

```python
print(targets)
tlong = targets.melt(id_vars="category", var_name="month", value_name="target_rs")
print(tlong.shape); print(tlong.head(5))
```

**Output**

```
    category  2026-10  2026-11  2026-12
0     Makeup    12000    12000    12000
1   Skincare    10000    10500    11000
2   Haircare     4000     4000     4000
3  Fragrance    13000    18000    15000
(12, 3)
    category    month  target_rs
0     Makeup  2026-10      12000
1   Skincare  2026-10      10000
2   Haircare  2026-10       4000
3  Fragrance  2026-10      13000
4     Makeup  2026-11      12000
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The targets are **wide**: one column per month. That is easy to read but hard to join, because the month is a column name, not a value.
- **Line 2** `.melt()` turns it **long**: `id_vars` stay as they are, each month column becomes a row, `var_name` names the new month column and `value_name` names the values. 4 categories × 3 months = 12 rows.

| Shape | Good for | Tool to get there |
|:--|:--|:--|
| wide (one column per month) | reading, reports | `.pivot_table()` |
| long (one row per category and month) | grouping, merging | `.melt()` |

### <font color='purple'>Quiz 3</font>

**Question:** What does this print?

```python
w = pd.DataFrame({"store": ["S1", "S2"], "Jan": [5, 7], "Feb": [6, 8]})
print(w.melt(id_vars="store").shape)
```

**Options:**
- A) (2, 3)
- B) (4, 2)
- C) (4, 3)
- D) (6, 2)

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: that is the original wide shape.
- **B)** Wrong: melt keeps `store` and adds `variable` and `value`, so 3 columns.
- **C)** Correct: 2 stores × 2 months = 4 rows; columns store, variable and value.
- **D)** Wrong: only the two month columns are melted.

---

## <font color='blue'>Topic 4: Build the Category-vs-Target Report</font> `24 min`

> <font color='purple'>**How did each category do against its target?**</font>

### <font color='green'>Example: groupby, merge, then pivot</font>

**Predict before running: What will happen?**

```python
actual = full.groupby(["category", "month"], as_index=False)["amount_rs"].sum()
rep = actual.merge(tlong, on=["category", "month"], validate="one_to_one")
rep["achieved_pct"] = (rep["amount_rs"] / rep["target_rs"] * 100).round(0)
print(rep.pivot_table(index="category", columns="month", values="achieved_pct"))
```

**Output**

```
month      2026-10  2026-11  2026-12
category                            
Fragrance    103.0    137.0     88.0
Haircare     107.0     94.0     26.0
Makeup       104.0     57.0     36.0
Skincare     108.0     88.0    184.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Group by two columns; `as_index=False` keeps them as ordinary columns, ready to merge. Long format: one row per category and month.
- **Line 2** Merge on **both** columns, so each actual meets the target for the same category and month. `validate="one_to_one"` checks each pair appears once on each side.
- **Line 4** Pivot back to wide for the report, because people read grids more easily than long lists.

<p align="center"><img src="images/groupby_01_target_grid.png" alt="Heatmap of revenue as percent of target by category and month: all categories near 100 percent in October; in December Skincare 184 percent, Fragrance 88, Makeup 36 and Haircare 26; Skincare would show 103 percent if the two new products were dropped" width="900"></p>

### <font color='green'>Extending it: what the dashboard showed</font>

```python
dec_skin = inner[(inner["category"] == "Skincare") & (inner["month"] == "2026-12")]["amount_rs"].sum()
print("Skincare Dec, inner merge:", dec_skin, "=", round(dec_skin / 11000 * 100), "% of target")
print("Skincare Dec, full       :", grid.loc["Skincare", "2026-12"], "=", round(grid.loc["Skincare", "2026-12"] / 11000 * 100), "% of target")
```

**Output**

```
Skincare Dec, inner merge: 11278 = 103 % of target
Skincare Dec, full       : 20265 = 184 % of target
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** The dashboard's inner join, filtered to Skincare in December.
- The inner join removed exactly the new launch: Skincare looked "just on target" at 103%, when it was at 184%.

### <font color='purple'>Quiz 4</font>

**Question:** What does this print?

```python
r = pd.DataFrame({"cat": ["X", "X", "Y"], "m": [1, 2, 1], "amt": [100, 200, 50]})
print(r.pivot_table(index="cat", columns="m", values="amt", aggfunc="sum").loc["Y", 2])
```

**Options:**
- A) 0
- B) nan
- C) 50
- D) An error, because Y has no month 2

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: pandas doesn't invent a 0 for a missing combination.
- **B)** Correct: Y has no row for month 2, so that cell of the grid is blank (`nan`).
- **C)** Wrong: 50 is Y's value for month 1.
- **D)** Wrong: the cell exists in the grid; it is just empty.

---

## <font color='blue'>Closing: Outcome & Summary</font> `12 min`

> <font color='purple'>**What should the category head do with the Skincare budget?**</font>

### <font color='green'>Outcome</font>

| Question | Dashboard (inner join) | Checked report |
|:--|:--|:--|
| December revenue | ₹29,799, down a third | ₹38,786, down 13% |
| Orders included | 113 of 120 | 120 of 120 |
| Skincare in December | 103% of target | 184% of target |
| Weakest categories in December | not examined | Haircare 26%, Makeup 36% |

> <font color='green'>**Therefore,**</font> the dashboard's December fall and its "just on target" Skincare both came from an inner join that silently dropped two new products missing from the product list. With a left join, a completed catalogue and row-count checks, Skincare reached 184% of its December target. Cutting the launch budget would cut the best performer. Haircare (26%) and Makeup (36%) are where December needs attention.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| groupby | `.groupby(col)[value].sum()` for one total; `.agg(name=(col, func))` for several summaries; group by a list for two levels. |
| merge | `how="inner"` drops unmatched rows silently; use `how="left"` with `indicator=True` to find them, `validate=` to catch repeats, and check row counts. |
| pivot_table and melt | `pivot_table` makes a readable grid; `melt` turns a wide sheet into rows you can group and merge. |
| Summarising for reporting | Long format to calculate and merge, wide format to present. |
| **Practical value** | The review kept funding the category that was working and focused on the two that weren't. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
