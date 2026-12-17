"""Runs the whole day with one design and checks twelve questions. Example: python try_design.py --replies newest --chat notes"""
import options
from window import DAY, whole_day

a, design = options.read("Are the needed facts in view when a question comes?")
r = whole_day(design)
for q, result in zip(DAY["questions"], r["results"]):
    print(f"  turn {q['turn']:2}  {result:12}{q['short']}")
print(f"Ready: {r['results'].count('ready')} of {len(r['results'])}")
print(f"Tokens sent: {r['sent']:,}. Largest request: {r['largest']:,}. Too big: {r['refused']} of {len(DAY['turns'])} requests.")
