"""Session 6. Before and after, on the same twelve questions and on six new ones. Example: python report.py --handbook list3 --fields needed --replies newest --chat notes"""
import csv
from pathlib import Path

import options
from window import DAY, build, check, whole_day

PRICE = 2.00  # dollars for one million input tokens. Put in the price of your own model

a, after = options.read("Compare a design with sending everything.")
before = options.EVERYTHING
b, c = whole_day(before), whole_day(after)
new = [(q, check(q, build(q["turn"], before, q["ask"])), check(q, build(q["turn"], after, q["ask"]))) for q in DAY["new_questions"]]
rows = [("same", q["turn"], q["short"], x, y) for q, x, y in zip(DAY["questions"], b["results"], c["results"])] + [("new", q["turn"], q["short"], x, y) for q, x, y in new]

print(f"{'':6}{'question':38}{'before':13}after")
for kind, turn, short, x, y in rows:
    print(f"{kind:6}{short:38}{x:13}{y}")
for name, kind in (("Same questions", "same"), ("New questions", "new")):
    part = [r for r in rows if r[0] == kind]
    print(f"{name}: ready {sum(r[3] == 'ready' for r in part)} before, {sum(r[4] == 'ready' for r in part)} after, of {len(part)}")
print(f"Requests that were too big: {b['refused']} before, {c['refused']} after")
print(f"Tokens for each request that was sent: {b['sent'] // max(1, 40 - b['refused']):,} before, {c['sent'] // max(1, 40 - c['refused']):,} after")
print(f"Input cost of the day after: ${c['sent'] / 1e6 * PRICE:.2f}")
Path("out").mkdir(exist_ok=True)
with open("out/report.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([("set", "turn", "question", "before", "after"), *rows])
print("Saved to out/report.csv")
