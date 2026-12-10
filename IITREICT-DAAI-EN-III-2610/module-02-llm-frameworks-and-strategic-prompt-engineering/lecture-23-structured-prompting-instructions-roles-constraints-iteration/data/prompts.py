import csv

V1 = "Summarise this week's returns data.\n\n{table}"

V2 = ("You are a returns analyst at an online fashion store.\n"
      "Task: write this week's returns update for the category managers.\n"
      "Rules:\n"
      "- Name the category with the highest return RATE (returns divided by orders), not the most returns.\n"
      "- Use only the numbers in the data.\n"
      "- At most 60 words.\n"
      "Format: exactly 3 bullet points, each starting with '- ': highest return rate, main reason, suggested action.\n\n"
      "DATA:\n{table}")

V3 = ("You are a returns analyst at an online fashion store.\n"
      "Task: report the category with the highest return rate this week.\n"
      "Rules: use only the data below; the return_rate_pct column is already calculated.\n"
      "Reply with only a JSON object with these keys: "
      '"category", "return_rate_pct", "main_reason", "action" (one sentence).\n\n'
      "DATA:\n{table}")


def week_rows(path, week):
    return [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["week"] == week]


def table_raw(rows):
    lines = ["category,orders,returns,top_reason"]
    for r in rows:
        lines.append(f"{r['category']},{r['orders']},{r['returns']},{r['top_reason']}")
    return "\n".join(lines)


def table_rated(rows):
    rated = []
    for r in rows:
        rate = round(int(r["returns"]) / int(r["orders"]) * 100, 1)
        rated.append((rate, r["category"], r["top_reason"]))
    rated.sort(reverse=True)
    lines = ["category,return_rate_pct,top_reason"]
    for rate, cat, reason in rated:
        lines.append(f"{cat},{rate},{reason}")
    return "\n".join(lines)

V4 = ("You are a returns analyst at an online fashion store.\n"
      "This week's highest return rate: {category}, {rate}% of orders returned. Main reason: {reason}.\n"
      "Write one suggested action for the category manager, at most 20 words.\n"
      "Reply with only a JSON object, with no code fences, using these keys: "
      '"category", "return_rate_pct", "main_reason", "action".')


def top_fact(rows):
    best = rows[0]
    for r in rows:
        if int(r["returns"]) / int(r["orders"]) > int(best["returns"]) / int(best["orders"]):
            best = r
    rate = round(int(best["returns"]) / int(best["orders"]) * 100, 1)
    return {"category": best["category"], "rate": rate, "reason": best["top_reason"]}
