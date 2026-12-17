"""Builds exactly what the assistant would be sent at one turn, and checks what is in it. No key and no internet needed."""
import json
import math
import re
from pathlib import Path

DAY = json.loads((Path(__file__).parent / "storm_day.json").read_text(encoding="utf-8"))
RECENT = 6  # how many turns "recent" means

DESIGNS = {
    "handbook": ["all", "best1", "best3", "list3"],  # everything, the best parts, or the best parts with a word list
    "fields": ["raw", "needed", "short"],       # every field of a tool reply, the ones we need, or very few
    "replies": ["all", "newest"],               # every tool reply of the day, or only the newest one
    "chat": ["all", "recent", "summary", "notes"],  # the whole chat, or recent turns with nothing, a summary or notes
}


def tokens(text):
    """An estimate: about 4 characters for one token in English. Real counts differ between models."""
    return math.ceil(len(text) / 4)


SAME = {"insulin": "medicine", "tablets": "medicine", "cold": "temperature", "hotel": "hotel overnight", "bike": "bicycle",
        "kids": "children", "camper": "vehicle", "van": "vehicle", "lost": "found"}  # what people say: what the handbook says


def words(text):
    """Single words in small letters. The last s goes, so that "schools" and "school" are the same word."""
    return {w.rstrip("s") for w in re.findall(r"[a-z]{3,}", text.lower())}


def search(question, parts, limit, same=None):
    """The simplest search that works: parts score for each word they share with the question. Rare words count more."""
    for said, written in (same or {}).items():
        if said.rstrip("s") in words(question):
            question += " " + written
    bags = [words(p["title"] + " " + p["text"]) for p in parts]
    rare = {w: math.log(len(parts) / sum(w in b for b in bags)) for w in words(question) if any(w in b for b in bags)}
    order = sorted(range(len(parts)), key=lambda i: (-round(sum(v for w, v in rare.items() if w in bags[i]), 6), i))
    return [parts[i] for i in order[:limit]]


def trim(rows, fields):
    """Keep only the fields we name. The order of the fields stays the same."""
    if fields == "raw":
        return rows
    keep = DAY["keep_fields"][fields]
    return [{k: v for k, v in row.items() if k in keep} for row in rows]


def notes_before(turn):
    """Notes have a name for each case. A new note with the same name takes the place of the old one."""
    notes = {}
    for t in DAY["turns"][: turn - 1]:
        notes.update(t.get("note", {}))
    return notes


def build(turn, design, ask=None):
    """Returns the parts of one request, in the order in which they are sent. "ask" replaces the question of that turn."""
    past, now = DAY["turns"][: turn - 1], dict(DAY["turns"][turn - 1])
    if ask:
        now = {"user": ask}
    book = {"all": lambda: DAY["handbook"],
            "best1": lambda: search(now["user"], DAY["handbook"], 1),
            "best3": lambda: search(now["user"], DAY["handbook"], 3),
            "list3": lambda: search(now["user"], DAY["handbook"], 3, SAME)}[design["handbook"]]()
    replies = [t["tool"] for t in past + [now] if "tool" in t]
    if design["replies"] == "newest":
        replies = replies[-1:]
    old, recent = (past, []) if design["chat"] == "all" else (past[:-RECENT], past[-RECENT:])
    say = lambda turns: "\n".join(f"Staff: {t['user']}\nAssistant: {t['reply']}" for t in turns)
    memory = {"all": lambda: "", "recent": lambda: "",
              "summary": lambda: "\n".join(t["gist"] for t in old),
              "notes": lambda: "\n".join(f"{k}: {v}" for k, v in notes_before(turn).items())}[design["chat"]]()
    return {
        "instructions": DAY["instructions"] + "\n" + DAY["tools"],
        "handbook": "\n".join(f"{p['title']}. {p['text']}" for p in book),
        "memory": memory,
        "chat": say(old if design["chat"] == "all" else recent),
        "tool replies": "\n".join(r["name"] + ": " + json.dumps(trim(r["rows"], design["fields"])) for r in replies),
        "question": now["user"],
    }


def check(question, parts):
    """too big, missing, old version, or ready. This looks for exact words. It does not judge a model's answer."""
    text = "\n".join(parts.values())
    if sum(map(tokens, parts.values())) > DAY["window"]:
        return "too big"
    if not all(any(way in text for way in need) for need in question["needs"]):  # each fact may be written in more than one way
        return "missing"
    return "old version" if question.get("old", "\0") in text else "ready"


def whole_day(design):
    sizes = [{k: tokens(v) for k, v in build(t, design).items()} for t in range(1, len(DAY["turns"]) + 1)]
    results = [check(q, build(q["turn"], design)) for q in DAY["questions"]]
    total = [sum(s.values()) for s in sizes]
    return {"sizes": sizes, "results": results, "sent": sum(t for t in total if t <= DAY["window"]), "largest": max(total), "refused": sum(t > DAY["window"] for t in total)}
