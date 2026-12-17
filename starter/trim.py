"""Session 4. Change KEEP, run this file, and see what you save and what you lose."""
import json

from window import DAY, tokens

KEEP = ["sailing", "status", "departs"]  # <- your list

# What staff ask about at the desk. Each line needs these fields.
MUST_ANSWER = {
    "Is it running?": ["sailing", "status"],
    "When does it leave, and where does it go?": ["from", "to", "date", "departs"],
    "Does a high camper fit?": ["max_height_cm", "free_car_places"],
    "Is there a lift?": ["ship", "lift"],
    "Is there a seat?": ["free_seats"],
}


def trim(rows, keep):
    return [{k: v for k, v in row.items() if k in keep} for row in rows]


def lost(keep):
    return [q for q, fields in MUST_ANSWER.items() if not set(fields) <= set(keep)]


if __name__ == "__main__":
    rows = DAY["turns"][8]["tool"]["rows"]  # the sailing list of turn 9
    before, after = tokens(json.dumps(rows)), tokens(json.dumps(trim(rows, KEEP)))
    print(f"Before: {before:,} tokens, {len(rows[0])} fields. After: {after:,} tokens, {len(trim(rows, KEEP)[0])} fields.")
    for q in lost(KEEP):
        print("  cannot answer:", q)
    print("Every question can be answered." if not lost(KEEP) else f"{len(lost(KEEP))} of {len(MUST_ANSWER)} questions lost their facts.")
